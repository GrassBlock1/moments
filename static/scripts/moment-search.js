const search = document.querySelector(".moment-search");
const form = search.querySelector("form");
const input = search.querySelector("input");
const status = search.querySelector("[role=status]");
const results = search.querySelector(".moment-search-results");
const more = search.querySelector(".moment-search-more");
const pageSize = 20;

let indexPromise;
let searchId = 0;
let matches = [];
let shown = 0;
let highlight;

function loadIndex() {
    indexPromise ??= fetch(search.dataset.index)
        .then(response => {
            if (!response.ok) throw new Error(`Search index: ${response.status}`);
            return response.json();
        })
        .catch(error => {
            indexPromise = undefined;
            throw error;
        });
    return indexPromise;
}

function appendHighlighted(element, text) {
    let offset = 0;
    for (const match of text.matchAll(highlight)) {
        if (match.index > offset) element.append(text.slice(offset, match.index));
        const mark = document.createElement("mark");
        mark.textContent = match[0];
        element.append(mark);
        offset = match.index + match[0].length;
    }
    if (offset < text.length) element.append(text.slice(offset));
}

function excerpt(body) {
    const match = body.matchAll(highlight).next().value;
    const start = match ? Math.max(0, match.index - 45) : 0;
    const end = Math.min(body.length, Math.max(start + 150, match ? match.index + match[0].length : 0));
    const text = body.slice(start, end).replace(/^[\uDC00-\uDFFF]|[\uD800-\uDBFF]$/g, "").trim();
    return `${start > 0 ? "…" : ""}${text}${end < body.length ? "…" : ""}`;
}

function resultItem(post) {
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = post.url;
    appendHighlighted(link, post.title);
    item.append(link);

    const metadata = document.createElement("p");
    const date = document.createElement("time");
    date.dateTime = post.date;
    date.textContent = post.date;
    metadata.append(date);
    if (post.tags.length) {
        const tags = document.createElement("span");
        tags.className = "moment-search-tags";
        appendHighlighted(tags, ` · ${post.tags.join(" · ")}`);
        metadata.append(tags);
    }
    item.append(metadata);

    if (post.body) {
        const preview = document.createElement("p");
        if (post.concealed) {
            preview.textContent = "正文已折叠，打开帖子查看。";
        } else {
            appendHighlighted(preview, excerpt(post.body));
        }
        item.append(preview);
    }
    return item;
}

function showMore() {
    const page = document.createDocumentFragment();
    const end = Math.min(shown + pageSize, matches.length);
    for (; shown < end; shown++) page.append(resultItem(matches[shown].post));
    const firstLink = page.querySelector("a");
    results.append(page);
    more.hidden = shown === matches.length;
    status.textContent = `找到 ${matches.length} 条帖子，已显示 ${shown} 条。`;
    return firstLink;
}

function titleMatches(post, terms) {
    let score = 0;
    for (const term of terms) {
        if (term.test(post.title)) {
            score++;
        } else if (!term.test(post.body) && !post.tags.some(tag => term.test(tag))) {
            return -1;
        }
    }
    return score;
}

async function runSearch(query) {
    const id = ++searchId;
    results.replaceChildren();
    more.hidden = true;
    if (!query) {
        matches = [];
        status.textContent = "输入关键词开始搜索。多个关键词用空格分隔。";
        return;
    }

    status.textContent = "正在加载搜索索引…";
    let posts;
    try {
        posts = await loadIndex();
    } catch {
        if (id === searchId) status.textContent = "搜索索引加载失败，请重新点击搜索。";
        return;
    }
    if (id !== searchId) return;

    const patterns = [...new Set(query.split(/\s+/))]
        .sort((a, b) => b.length - a.length)
        .map(term => term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
    const terms = patterns.map(pattern => new RegExp(pattern, "iu"));
    matches = [];
    for (const post of posts) {
        const score = titleMatches(post, terms);
        if (score >= 0) matches.push({ post, score });
    }
    matches.sort((a, b) => b.score - a.score);
    if (!matches.length) {
        status.textContent = "没有找到匹配的帖子，试试其他关键词。";
        return;
    }

    highlight = new RegExp(patterns.join("|"), "giu");
    shown = 0;
    showMore();
}

function restoreQuery() {
    input.value = (new URLSearchParams(location.hash.slice(1)).get("q") ?? "").slice(0, input.maxLength);
    runSearch(input.value.trim());
}

form.addEventListener("submit", event => {
    event.preventDefault();
    const query = input.value.trim();
    const hash = query ? `#${new URLSearchParams({ q: query })}` : "";
    history.replaceState(null, "", `${location.pathname}${location.search}${hash}`);
    runSearch(query);
});
more.addEventListener("click", () => showMore()?.focus());
window.addEventListener("hashchange", restoreQuery);
restoreQuery();
