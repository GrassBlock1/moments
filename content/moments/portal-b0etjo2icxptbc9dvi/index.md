{
  "title": "最近网易云音乐破天荒的更新了它的网页端（也不能说是更新，而是造了个新的界面和桌面版客户端一样的网页版，但是原来的还在） 如果你想体验一下的话，这…",
  "date": "2025-11-14T14:43:29.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B0EtjO2ICxpTbc9DVI",
    "url": "https://portal.gb0.dev/notice/B0EtjO2ICxpTbc9DVI",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [
      {
        "file": "attachment-1.png",
        "type": "image",
        "description": "新版本网易云音乐以及修复样式的截图",
        "url": "https://objects.portal.gb0.dev/media/2779651efda5f65ca7abb62167cca17eaa2dbbb3daa15e5ed20f1708b09d363b.png"
      }
    ],
    "poll": []
  }
}

{{< portal-status >}}

最近网易云音乐破天荒的更新了它的网页端（也不能说是更新，而是造了个新的界面和桌面版客户端一样的网页版，但是原来的还在）

如果你想体验一下的话，这是链接 https://music.163.com/st/webplayer （需要登录账号）

今天用了相当久，发现了它的一些问题，于是写了个 usercss 解决了这些问题：
- 没有自动深色模式
- 深色模式没办法自定义配色
- 侧边栏滚动条莫名其妙的背景以及切边


源码喵：
https://codeberg.org/grassblock/usertweaks/src/branch/master/styles/netease-cloud-music/st-webplayer-fixes.user.css

安装喵：
https://codeberg.org/grassblock/usertweaks/raw/branch/master/styles/netease-cloud-music/st-webplayer-fixes.user.css

使用办法：
安装 [stylus](https://add0n.com/stylus.html) 插件，然后点击上面的安装链接就可以了

{{< /portal-status >}}
