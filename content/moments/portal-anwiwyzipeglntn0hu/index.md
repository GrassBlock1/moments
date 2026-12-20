{
  "title": "写了个 bilibili 用的仅播放音频的脚本。如果你经常拿它当音乐播放器放在后台那么这个脚本会非常有用。 脚本源码及安装 （点击“原始文件”即…",
  "date": "2024-10-30T08:45:28.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "AnWiWyZiPegLNTN0hU",
    "url": "https://portal.gb0.dev/notice/AnWiWyZiPegLNTN0hU",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [
      {
        "file": "attachment-1.png",
        "type": "image",
        "description": "附件 1",
        "url": "https://objects.portal.gb0.dev/media/d5e8f57cdb4064a41e930b348fe713062acab949ed5a62df54c0492a43a90618.png"
      }
    ],
    "poll": []
  }
}

{{< portal-status >}}

写了个 bilibili 用的仅播放音频的脚本。如果你经常拿它当音乐播放器放在后台那么这个脚本会非常有用。

[脚本源码及安装](https://codeberg.org/grassblock/usertweaks/src/branch/master/js/bilibili/bili-audio-only.user.js) （点击“原始文件”即可安装）

原理是将视频元素替换成音频元素，好在b站的播放控件是比较通用的所以不用动太大刀子。

因为是比较纯粹的替换所以对其它的插件/脚本的兼容性比较好（除了专门针对视频的，如画中画显示弹幕、画质增强等等，都会兼容）。

效果如图：

{{< /portal-status >}}
