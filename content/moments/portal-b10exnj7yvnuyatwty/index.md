{
  "title": "经过我反复的尝试与修改，以及走了很多次的 Trace，我终于把 Cloudflare 缓存的问题修好了，我发现问题出在： 我在帖子中的的 URL…",
  "date": "2025-12-07T15:44:05.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B10exNj7yvNuyaTWTY",
    "url": "https://portal.gb0.dev/notice/B10exNj7yvNuyaTWTY",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

经过我反复的尝试与修改，以及走了很多次的 Trace，我终于把 Cloudflare 缓存的问题修好了，我发现问题出在：
1. 我在帖子中的的 URL 重写规则写错了，我没有 url 匹配的两个条件用括号括起来（`(http.request.full_uri wildcard "https://akko-media.gb0.dev/media*" or http.request.full_uri wildcard "https://akko-media.gb0.dev/proxy*")`），导致碰到第一个 url 匹配就重写了两次，导致无论如何都会被加上 webp 参数，应该是它们两个取或算是一个条件
2. 我把原有的缓存规则写错了，把两个 URL 匹配写成并集了，导致匹配不上，之前能工作的原因完全是我之前添加的“缓存所有内容”的规则

总之，缓存什么的现在是正常工作了

{{< /portal-status >}}
