{
  "title": "darkman 的怪事情",
  "date": "2024-12-20T00:57:18.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "ApDkx96ihJV9DWK4IK",
    "url": "https://portal.gb0.dev/notice/ApDkx96ihJV9DWK4IK",
    "visibility": "public",
    "spoiler": "darkman 的怪事情",
    "sensitive": false,
    "attachments": [],
    "poll": []
  },
  "summary": "darkman 的怪事情"
}

{{< portal-status >}}

也不知道是哪边炸了，即使已经切换过模式并且跑过一次脚本，每次注销重新登录 systemd user 启动的 darkman 都要重新跑一遍对应模式的脚本，得反复重新登录个几回才停下来

然后我给 bash 脚本里写了个判断逻辑当检测到要切换的模式与当前模式下相反（大概就在 light-mode.d 里面的脚本写 darkman get == dark）的时候才执行，结果它是先设置的模式，再执行的脚本，就这么说吧，脚本是晚上改的，我早上起床的时候看它还在暗色模式

{{< /portal-status >}}
