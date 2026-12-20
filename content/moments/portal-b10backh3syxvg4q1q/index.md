{
  "title": "这是我用了一天的时间 vibe 和测试弄出来的一个适用于 akkoma/pleroma 的缓存反代，和 varnish 不同的是，它会自动地根据…",
  "date": "2025-12-07T15:01:39.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B10bAckH3SyXVG4Q1Q",
    "url": "https://portal.gb0.dev/notice/B10bAckH3SyXVG4Q1Q",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [
      {
        "file": "attachment-1.png",
        "type": "image",
        "description": "规则添加失败",
        "url": "https://objects.portal.gb0.dev/media/70b12b2a75613bf02e05edd30b4fcf0b7e4b0b446526165ce17244726b0f5dee.png"
      }
    ],
    "poll": []
  }
}

{{< portal-status >}}

这是我用了一天的时间 vibe 和测试弄出来的一个适用于 akkoma/pleroma 的缓存反代，和 varnish 不同的是，它会自动地根据客户端对于图片格式的支持优化图片，不需要对图片文件做任何的改动。

https://github.com/BlockG-ws/akkoproxy

因为我还没在本地打 tag 搞 release，可以在 nightly.link 下载二进制。
https://nightly.link/BlockG-ws/akkoproxy/workflows/ci/master?preview

现在目前来说，应该是可以用的状态，你可以查看这个帖子下面发出来的图片，请求响应里面应该会有一个 'via:akkoproxy/0.1.0' 的 http 头。

不过目前有个大问题，除非把 Cloudflare 的缓存功能针对性的关掉，否则不给 Cloudflare 打钱这个缓存会在第一次请求后直接被缓存，而不管客户端支不支持对应的图片格式，返回的都是第一次请求的返回的格式，并且我发现 README.md 里面写的步骤提到的规则是坏的（如下图所示，相关的内容是 copilot 写的我还没改），我不知道该怎么办比较好，欢迎各位提出建议。

追记：我后来把重写规则改成这样
```
(http.request.full_uri wildcard "https://akko-media.gb0.dev/media*" or http.request.full_uri wildcard "https://akko-media.gb0.dev/proxy*" and http.request.headers["accept"][0] contains "avif")
```
不知为何我用 curl 请求到的结果和浏览器的还是一样的

可能我确实得把缓存机制改改了

{{< /portal-status >}}
