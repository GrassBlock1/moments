{
  "title": "从 Minecraft wiki 可知一个游戏日是现实里的 20 分钟，计算可知如果要把一个从 0 游戏刻一直放到 24 * 1000 游戏刻（…",
  "date": "2025-02-23T01:53:50.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "ArOZOc24rzITr6GLPU",
    "url": "https://portal.gb0.dev/notice/ArOZOc24rzITr6GLPU",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

从 Minecraft wiki 可知一个游戏日是现实里的 20 分钟，计算可知如果要把一个从 0 游戏刻一直放到 24 * 1000 游戏刻（正好是一游戏日，一游戏刻大概是 50ms）的视频慢放到现实倍速需要约 x0.139 倍

又因为在 Java 版 1.20.3 开始 /tick rate 可以改变游戏刻速率，设置为 1 应该就行

所以大概率可以通过如此版本的 replay mod 导出一个一游戏日对应现实时刻的视频

然后用 mpv / 支持首次播放时指定起始时间和播放速率的播放器播放视频作为壁纸就好了

又或者可以搞一个 web 服务对这个进行实时直播 + 网页壁纸应该就行

{{< /portal-status >}}
