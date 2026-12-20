{
  "title": "网站开发记录之接入联邦宇宙的评论区",
  "date": "2025-05-07T10:04:15.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "AtqaflpHsjKPYPC3aC",
    "url": "https://portal.gb0.dev/notice/AtqaflpHsjKPYPC3aC",
    "visibility": "public",
    "spoiler": "网站开发记录之接入联邦宇宙的评论区",
    "sensitive": true,
    "attachments": [
      {
        "file": "attachment-1.png",
        "type": "image",
        "description": "示例",
        "url": "https://objects.portal.gb0.dev/media/44476dd10575305f73f1c54a5828a7ee3e959adc30e5b26e1e6ec588de2db99f.png"
      }
    ],
    "poll": []
  },
  "summary": "网站开发记录之接入联邦宇宙的评论区"
}

{{< portal-status >}}

最近在尝试写一个 Astro 的网站，顺便把 https://portal.gb0.dev/notice/AtR50QwQfhoNNRLRmC 提到的功能做了一下

实践过程中发现：
- 不管是哪个实现，搜索 API 都是需要鉴权的，为了防止token泄露，反代是一定需要的（而且适当的缓存可以缓解对应实例的流量压力），至于获取的实例是什么（在能够正常联邦的实例上）几乎不重要，只需要从那个实例拿到发相关博文的账户id就可以了（如果你想一下子获取所有分享这篇博文的评论帖子那连账户id都不用写，不过我建议还是写一下，因为有人还是会反感自己的帖子莫名其妙的出现在别人的网站上）
- akkoma 获取一个 access token 挺麻烦的...得手动进行 oauth
- account_id 在 mastodon 获取的方式比较特别，得打开自己的个人资料然后开开发者工具看（不知道有没有更方便的方法）
- 要获取一个帖子的回复，需要 https://api.pleroma.social/#operation/StatusController.context 这个 API，为此需要另外修改代码

{{< /portal-status >}}
