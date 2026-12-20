{
  "title": "写博文的方案",
  "date": "2026-04-30T02:48:33.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B5o1jVRCFiIVqcPOqm",
    "url": "https://portal.gb0.dev/notice/B5o1jVRCFiIVqcPOqm",
    "visibility": "public",
    "spoiler": "写博文的方案",
    "sensitive": false,
    "attachments": [],
    "poll": []
  },
  "summary": "写博文的方案"
}

{{< portal-status >}}

是这样的，我目前在用 notion 搭配 elog 作为写博文的方案，但是最近自建瘾犯了想把这些转移到自己能够控制的范围。
目前的工作流是这样的：
我在 Notion 的数据库创建一个新页面，写完在 Notion 将文章标记为“已发布”，从而触发 GitHub Actions 的 webhook，让 elog 把这篇文章下载下来，放在文章的目录，并且推送到 GitHub，随后触发另外一个 GitHub Actions 构建。
因此我想到了几个替代方案：
- 用自建的 getoutline.com 替换 notion，这是成本最低的，缺点是 outline 不是完全自由的，而且没有解决 elog 还在用 commonjs 导致没办法构建的问题
- 用思源笔记然后手写一套实现，缺点是思源的 API 文档做的太烂了，我看了三回都不知道怎么获取一篇文章的 markdown，设备之间的同步要么用插件，要么注册官方账号，要么顺带买个会员用 WebDAV
- 用 Trilium Next，好处是全都是开源的，缺点是还是得手写实现，而且 Android 的客户端是第三方做的，试用了一圈感觉很创，连带格式的文本都不能写
- 用 Joplin，缺点是客户端太丑了，尤其是手机上的客户端，有一种 material 了但没完全 material 的美，而且看起来没有公开的 HTTP API 文档，它保存的格式也不是 markdown，不装客户端似乎也没办法拿到文章的内容，氨醛这一块
- 用 Obsidian，好处是保存的是 markdown，可以直接拿来用，缺点是它没有源码，多设备之间虽然有同步插件，但是因为我希望 obsidian 库和博客仓库本身分开，所以如何将它下面的子目录同步到博客的仓库又成为了另外一个问题，git submodule 好像也不能这样做，另外就是怎么在手机上方便地触发这个同步又成了另外一个问题
- 最后的办法就是 syncthing，好处是不挑编辑器，能写 markdown 就行，但和 obsidian 一样，怎么把文章送到博客仓库是一个问题，怎么触发同步是另外一个问题

我可能还是太挑剔了...

{{< /portal-status >}}
