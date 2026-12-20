{
  "title": "似乎免费版本的 Cloudflare 不能使用 Vary 头来识别缓存，导致刚才缓存错乱，新的图片加载不出来了…待更多的研究 所以暂时不提供回退…",
  "date": "2025-12-06T11:13:20.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B0yCHQKeiddTrSJUDQ",
    "url": "https://portal.gb0.dev/notice/B0yCHQKeiddTrSJUDQ",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

似乎免费版本的 Cloudflare 不能使用 Vary 头来识别缓存，导致刚才缓存错乱，新的图片加载不出来了...待更多的研究

所以暂时不提供回退机制

然后就是目前返回 Content-Type 头不对的问题，应该是因为 akkoma 是按照后缀名返回的，我需要手动修改一下

{{< /portal-status >}}
