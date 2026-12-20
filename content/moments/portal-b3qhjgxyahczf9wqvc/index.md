{
  "title": "又搞了个可以从网上拿种子的随机数生成器，目前添加了三个来源（drand、nist 和 qrng，都可以在源码看到），未来大概还会添加一个参数用于…",
  "date": "2026-03-02T14:04:24.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B3qhjgXYAhCzF9WQVc",
    "url": "https://portal.gb0.dev/notice/B3qhjgXYAhCzF9WQVc",
    "visibility": "unlisted",
    "spoiler": "",
    "sensitive": false,
    "attachments": [
      {
        "file": "attachment-1.jpg",
        "type": "image",
        "description": "部分源码和效果展示",
        "url": "https://objects.portal.gb0.dev/media/0e05b491e151578bb07f48505031ea4cf884e13a181ed3700a5e3bdcfe2eeac0.jpg"
      }
    ],
    "poll": []
  }
}

{{< portal-status >}}

又搞了个可以从网上拿种子的随机数生成器，目前添加了三个来源（drand、nist 和 qrng，都可以在源码看到），未来大概还会添加一个参数用于显示这个随机数是怎么来的

写完之后发现我自己用的 fish shell 的 random 生成的随机数似乎不甚“密码学安全”（鉴定为盐吃多了——闲得），明天有空写一个替代放进来，不过因为 rand 名字被用了，我还得想点新的...

{{< /portal-status >}}
