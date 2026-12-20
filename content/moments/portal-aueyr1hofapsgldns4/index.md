{
  "title": "网站开发之当突然发疯特别注重可访问性",
  "date": "2025-05-19T04:28:17.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "AuEyr1hoFApsgLdNS4",
    "url": "https://portal.gb0.dev/notice/AuEyr1hoFApsgLdNS4",
    "visibility": "public",
    "spoiler": "网站开发之当突然发疯特别注重可访问性",
    "sensitive": false,
    "attachments": [
      {
        "file": "attachment-1.jpg",
        "type": "image",
        "description": "深色模式下的测试结果",
        "url": "https://objects.portal.gb0.dev/media/49e36bba57a3beeeb107a27303dd7808b0facf681bf5fd3c1c46befeaeb5ef02.jpg"
      },
      {
        "file": "attachment-2.jpg",
        "type": "image",
        "description": "浅色模式下的测试结果",
        "url": "https://objects.portal.gb0.dev/media/32500ff79124c7cbac9faecd60bb534423b25420b1abc1f52e087d18dab73c4d.jpg"
      }
    ],
    "poll": []
  },
  "summary": "网站开发之当突然发疯特别注重可访问性"
}

{{< portal-status >}}

事实证明，原版的 nord theme 并不是很适合对 accessibility 有强要求的网站设计（如果完全按照文档的话至少在对比度层面还是有点低了），所以还是得找\[像这样的加了更多颜色的调色盘\](https://code.grida.co/community/file/1111243962858504099)  
  
以及 CSS 层面的降低 opacity 虽然看起来是把颜色深度降低了，但从 accessibility 的层面来说还是换个颜色和降低字重更实在一点  
  
然后恭喜我自己把 lighthouse 测试的结果从只有 accessibility 84 拉到拉到了全绿，虽然作用不大（缩）

{{< /portal-status >}}
