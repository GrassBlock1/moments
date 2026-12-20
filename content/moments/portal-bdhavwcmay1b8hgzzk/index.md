{
  "title": "花了一晚上时间把 akkoma 的容器架构迁移到 quadlet ，并且给 akkoma 用的代理实现换成能比较好分流的 mihomo 了，迁移…",
  "date": "2026-12-09T13:22:58.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "BDHAvwCMAY1b8HgZzk",
    "url": "https://portal.gb0.dev/notice/BDHAvwCMAY1b8HgZzk",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [
      {
        "file": "attachment-1.png",
        "type": "image",
        "description": "附件 1",
        "url": "https://objects.portal.gb0.dev/media/97c32d640a3d8e34786dc616dd888a968201c7fead4eb7107cfc1a9e00953f97.png"
      },
      {
        "file": "attachment-2.png",
        "type": "image",
        "description": "附件 2",
        "url": "https://objects.portal.gb0.dev/media/084788419644c6b883691cd345607a9e7b3a888fdb6f26c2cd7d710cf5af7aaf.png"
      }
    ],
    "poll": []
  }
}

{{< portal-status >}}

花了一晚上时间把 akkoma 的容器架构迁移到 quadlet ，并且给 akkoma 用的代理实现换成能比较好分流的 mihomo 了，迁移虽然因为之前让大肥鱼写过配置了比较容易，但是迁移后各种问题也是真的：

比如说 akkoma 的 http 请求实现竟然会把 http 代理的地址当作 Host 头给 Meilisearch 发过去导致走了两遍代理，又比如说 akkoma 在调用 Meilisearch 的时候参数写反了导致什么都搜不出来，我看到大肥鱼说出来的时候真的太难绷了

这两天给 akkoma 开一个 issue 吧...这些问题还是太奇怪了

哦对了你们看看从我的实例发过来的请求有没有走 Cloudflare WARP，这个还真不知道怎么确认

{{< /portal-status >}}
