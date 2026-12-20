{
  "title": "似乎 misskey 不会认为我这个账号在 @me@gb0.dev（而是直接 @me@portal.gb0.dev，可能是 misskey 的老…",
  "date": "2024-10-06T07:42:09.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "AmisY2R2oNYSK7Fcf2",
    "url": "https://portal.gb0.dev/notice/AmisY2R2oNYSK7Fcf2",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

似乎 misskey 不会认为我这个账号在 @me@gb0.dev（而是直接 @me@portal.gb0.dev，可能是 misskey 的老毛病了） ...不知道怎么回事，用了好几个实例也搜不到这个账户...联合还有点问题...我用自己的账号转发了这个帖子，我这边却没有收到通知

但我用 curl 看 `https://portal.gb0.dev/.well-known/webfinger?resource=acct:me@gb0.dev` 又是能正常找到我自己的（

`https://gb0.dev/.well-known/host-meta` 也被我用 Cloudflare Workers 301 跳转到这里了（

窝暂且蒙古（

{{< /portal-status >}}
