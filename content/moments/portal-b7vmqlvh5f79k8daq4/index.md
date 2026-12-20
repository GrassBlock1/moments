{
  "title": "archlinux cn 社区的群友在其博客上公开披露了一个影响 KDE Plasma 桌面环境的严重安全漏洞。该漏洞允许 Flatpak 等沙…",
  "date": "2026-07-02T11:32:16.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B7vMqLVh5f79K8dAQ4",
    "url": "https://portal.gb0.dev/notice/B7vMqLVh5f79K8dAQ4",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

archlinux cn 社区的群友在其博客上公开披露了一个影响 KDE Plasma 桌面环境的严重安全漏洞。该漏洞允许 Flatpak 等沙箱化应用逃逸沙箱限制，在宿主机上以无限制权限执行任意代码。恶意应用可以通过伪造自身窗口标识（app_id）并篡改 `/proc/PID/cmdline`，从而在任务栏右键点击应用图标“打开新窗口”或者对着其点击鼠标中键时（注：二者实际上是同一种操作），KDE Plasma 会不加验证地直接在宿主机上执行攻击者指定的二进制文件。其早在 2026 年 4 月 1 日即向 KDE 安全团队报告该漏洞，并提供了完整的概念验证代码，但超过 90 天后漏洞仍未得到修复，截至当下的 Plasma 6.7 测试版本，问题依然存在。目前该项目已被迫公开发布，暂无官方补丁可用。

详情查看： https://blog.kimiblock.top/2026/07/01/arbitrary-code-execution-in-kde-plasma/

最初的时候这个群友只是在 arch cn nsfw 提了一句有漏洞这件事，但比较负责任的并没有披露任何详细信息，事到如今终于解开谜团，我不知道这该怎么说，kde 团队又会怎么回应

因为这个所谓的漏洞披露十分甚至九分新鲜，暂时并没有任何用户侧的修补方案，建议对此担心的各位暂时不要使用任何 flatpak 应用（以及任何基于 bwrap 的沙盒应用），并且等待后续更新。

特别感谢： deepseek 帮我总结了网页内容，一大堆英文看起来头疼（

{{< /portal-status >}}
