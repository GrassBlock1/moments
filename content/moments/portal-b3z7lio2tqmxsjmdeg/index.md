{
  "title": "全体目光向我看齐，看我看我，现在可以用以下任意一种方式安装这个 cli 了： 第一种是用 go install 安装： go install g…",
  "date": "2026-03-06T15:29:01.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B3z7LIO2TQmxSJmdEG",
    "url": "https://portal.gb0.dev/notice/B3z7LIO2TQmxSJmdEG",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

全体目光向我看齐，看我看我，现在可以用以下任意一种方式安装这个 cli 了：

第一种是用 go install 安装：
```
go install gb0.dev/g/cli/gb@latest
```

这种办法最通用，几乎任何支持 Go 的平台都能用。

虽然我没在 Windows 和 Mac 上做测试，但大多数功能应该可以用...

第二种是通过脚本：

```
curl https://gb0.dev/g/cli/gb | bash
```

只能在 Linux 用。目前只是一个自动的 git clone && go install 脚本，未来或许根据架构下载二进制。

欢迎朋友们多多体验，并向我提出 bug 和反馈建议，另外为了方便大家开 PR，仓库在 GitHub 和 codeberg 也有镜像，放在项目的 README。

{{< /portal-status >}}
