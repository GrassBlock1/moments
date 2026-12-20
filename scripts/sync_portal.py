#!/usr/bin/env python3
import argparse
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import sys
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

API = "https://portal.gb0.dev/api/v1/accounts/me/statuses"
EMOJI_API = "https://portal.gb0.dev/api/v1/custom_emojis"
ACCOUNT = "AmiSAaBQg1qfRkPs92"
PORTAL = "portal.gb0.dev"
MEDIA_HOSTS = {PORTAL, "objects.portal.gb0.dev", "akko-media.gb0.dev"}
USER_AGENT = "Moments/1.0 (+https://moments.lab.gb0.dev/)"
SITE = Path(__file__).resolve().parents[1]
CONTENT = SITE / "content" / "moments"
EMOJI_CODE = re.compile(r":([A-Za-z0-9_-]+):")
PAGE_SIZE = 40
SUFFIXES = {
    "image/jpeg": ".jpg", "image/png": ".png", "image/gif": ".gif",
    "image/webp": ".webp", "image/avif": ".avif",
    "video/mp4": ".mp4", "video/webm": ".webm", "video/quicktime": ".mov",
    "audio/mpeg": ".mp3", "audio/mp4": ".m4a", "audio/ogg": ".ogg",
    "audio/wav": ".wav", "audio/flac": ".flac", "audio/aac": ".aac",
}


def allowed_url(url, hosts):
    parts = urlsplit(url)
    return parts.scheme == "https" and parts.netloc.lower() in hosts


class PortalRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not allowed_url(newurl, MEDIA_HOSTS):
            raise ValueError(f"unexpected Portal redirect host: {urlsplit(newurl).netloc}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def open_remote(opener, url):
    parts = urlsplit(url)
    url = parts._replace(path=quote(parts.path, safe="/%:@!$&'()*+,;=")).geturl()
    return opener.open(Request(url, headers={"User-Agent": USER_AGENT}), timeout=30)


class PostText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "br":
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in {"p", "div", "li", "blockquote"}:
            self.parts.append("\n\n")

    def handle_data(self, data):
        self.parts.append(data)


def post_text(html):
    parser = PostText()
    parser.feed(html)
    parser.close()
    return "".join(parser.parts).strip()


def article_body(status, text):
    source = (status.get("akkoma") or {}).get("source") or {}
    if source.get("mediaType") == "text/markdown":
        body = source.get("content") or ""
    else:
        body = (source.get("content") or "") if source.get("mediaType") == "text/plain" else text
        body = re.sub(r"([\\`*_~{}\[\]<>#+!|])", r"\\\1", body).replace("\n", "  \n")
    # Remote Markdown is content, not an invocation of a local Hugo shortcode.
    return re.sub(r"\{\{([<%])", r"&#123;{\1", body.strip())


def write_atomic(path, write):
    out = NamedTemporaryFile(dir=path.parent, suffix=".part", delete=False)
    temporary = Path(out.name)
    try:
        with out:
            write(out)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def download_media(opener, attachment, bundle, index):
    url = attachment.get("url") or attachment.get("remote_url")
    if not url or not allowed_url(url, MEDIA_HOSTS):
        raise ValueError(f"unexpected attachment URL for {bundle.name}: {url!r}")
    description = attachment.get("description") or f"附件 {index}"
    try:
        response = open_remote(opener, url)
    except HTTPError as exc:
        if exc.code not in {404, 410}:
            raise
        exc.close()
        return {"url": url, "description": description, "unavailable": exc.code}

    with response:
        mime = response.headers.get_content_type()
        if mime == "application/octet-stream":
            mime = (attachment.get("pleroma") or {}).get("mime_type") or mime
        if mime in {"text/html", "application/xhtml+xml"}:
            raise ValueError(f"expected an attachment, received {mime}: {url}")
        suffix = SUFFIXES.get(mime)
        filename = f"attachment-{index}{suffix or '.bin'}"
        write_atomic(bundle / filename, lambda out: shutil.copyfileobj(response, out))
    return {
        "file": filename,
        "type": mime.partition("/")[0] if suffix else "file",
        "description": description,
        "url": url,
    }


def archive_post(opener, directory, status):
    if (status.get("visibility") not in {"public", "unlisted"} or status.get("reblog")
            or (status.get("account") or {}).get("id") != ACCOUNT):
        return 0, 0, 0
    post_id = status["id"]
    if not re.fullmatch(r"[A-Za-z0-9]+", post_id):
        raise ValueError(f"invalid Portal post ID: {post_id!r}")
    bundle = directory / f"portal-{post_id.lower()}"
    article = bundle / "index.md"
    if article.exists():
        return 0, 0, 0
    source = status.get("url") or status.get("uri")
    if not source or not allowed_url(source, {PORTAL}):
        raise ValueError(f"missing Portal permalink for {post_id}")

    bundle.mkdir(exist_ok=True)
    media = [download_media(opener, attachment, bundle, i)
             for i, attachment in enumerate(status.get("media_attachments") or [], 1)]
    spoiler = status.get("spoiler_text") or ""
    sensitive = bool(status.get("sensitive"))
    text = post_text(status.get("content") or "")
    excerpt = " ".join(text.split())
    title = spoiler or ("敏感内容" if sensitive else excerpt[:72] + ("…" if len(excerpt) > 72 else ""))
    metadata = {
        "title": title or "Portal 动态",
        "date": status["created_at"],
        "type": "portal",
        "top": 0,
        "portal": {
            "id": post_id,
            "url": source,
            "visibility": status["visibility"],
            "spoiler": spoiler,
            "sensitive": sensitive,
            "attachments": media,
            "poll": [option["title"] for option in (status.get("poll") or {}).get("options", [])],
        },
    }
    if spoiler or sensitive:
        metadata["summary"] = title
    front_matter = json.dumps(metadata, ensure_ascii=False, indent=2)
    body = article_body(status, text)
    markdown = f"{front_matter}\n\n{{{{< portal-status >}}}}\n\n{body}\n\n{{{{< /portal-status >}}}}\n"
    write_atomic(article, lambda out: out.write(markdown.encode("utf-8")))
    unavailable = sum("unavailable" in item for item in media)
    return 1, len(media) - unavailable, unavailable


def sync(directory, opener, full=False):
    cursor = directory / ".portal-cursor"
    query = {"limit": PAGE_SIZE, "exclude_reblogs": "true"}
    if cursor.is_file() and not full:
        query["since_id"] = cursor.read_text(encoding="utf-8").strip()
    latest = None
    scanned = written = downloaded = unavailable = 0
    directory.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=6) as workers:
        while True:
            with open_remote(opener, f"{API}?{urlencode(query)}") as response:
                page = json.load(response)
            if not isinstance(page, list):
                raise ValueError("Portal statuses API did not return a list")
            if not page:
                break
            latest = latest or page[0]["id"]
            scanned += len(page)
            for posts, files, missing in workers.map(lambda row: archive_post(opener, directory, row), page):
                written += posts
                downloaded += files
                unavailable += missing
            if scanned % 200 == 0:
                print(f"Checked {scanned} posts; saved {written} articles and {downloaded} attachments.", flush=True)
            if len(page) < PAGE_SIZE:
                break
            next_id = page[-1]["id"]
            if next_id == query.get("max_id"):
                raise ValueError("Portal pagination did not advance")
            query["max_id"] = next_id
    if latest is not None:
        write_atomic(cursor, lambda out: out.write(f"{latest}\n".encode("utf-8")))
    print(f"Saved {written} articles and {downloaded} attachments; source attachments unavailable: {unavailable}.")


def download_emoji(opener, directory, emoji):
    code = emoji["shortcode"]
    url = emoji.get("url") or emoji.get("static_url")
    if not url or not allowed_url(url, MEDIA_HOSTS):
        return code, None
    try:
        with open_remote(opener, url) as response:
            mime = response.headers.get_content_type()
            suffix = SUFFIXES.get(mime)
            if not mime.startswith("image/") or not suffix:
                return code, None
            filename = code + suffix
            write_atomic(directory / filename, lambda out: shutil.copyfileobj(response, out))
    except HTTPError as exc:
        if exc.code not in {404, 410}:
            raise
        exc.close()
        return code, None
    return code, filename


def sync_emojis(site, content, opener):
    assets = site / "assets" / "portal-emoji"
    index = site / "data" / "portal_emojis.json"
    archived = json.loads(index.read_text(encoding="utf-8")) if index.is_file() else {}
    codes = set()
    for article in content.glob("portal-*/index.md"):
        codes.update(EMOJI_CODE.findall(article.read_text(encoding="utf-8")))
    pending = {code for code in codes if code not in archived or not (assets / archived[code]).is_file()}
    if not pending:
        return

    with open_remote(opener, EMOJI_API) as response:
        registry = json.load(response)
    if not isinstance(registry, list):
        raise ValueError("Portal custom emoji API did not return a list")
    matches = [emoji for emoji in registry if emoji["shortcode"] in pending]
    if not matches:
        return

    assets.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=6) as workers:
        downloaded = {code: filename for code, filename in
                      workers.map(lambda emoji: download_emoji(opener, assets, emoji), matches) if filename}
    if downloaded:
        archived.update(downloaded)
        index.parent.mkdir(parents=True, exist_ok=True)
        data = json.dumps(archived, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        write_atomic(index, lambda out: out.write(data.encode("utf-8")))
    print(f"Saved {len(downloaded)} custom emoji; referenced instance emoji unavailable: {len(matches) - len(downloaded)}.")


def main():
    parser = argparse.ArgumentParser(description="Archive Portal posts, attachments and custom emoji for Hugo.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--all", action="store_true", help="scan the entire timeline again without overwriting local articles")
    mode.add_argument("--emojis-only", action="store_true", help="download missing custom emoji for existing articles")
    args = parser.parse_args()
    try:
        opener = build_opener(PortalRedirects())
        if not args.emojis_only:
            sync(CONTENT, opener, full=args.all)
        sync_emojis(SITE, CONTENT, opener)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Portal sync stopped: {exc}\n")


if __name__ == "__main__":
    main()
