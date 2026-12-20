{
  "title": "今天发现： ~►go install gb0.dev/g/cli@latest go: downloading gb0.dev/g/cli v0…",
  "date": "2026-03-05T02:50:55.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B3vxAd4BfFnXOLtRY0",
    "url": "https://portal.gb0.dev/notice/B3vxAd4BfFnXOLtRY0",
    "visibility": "unlisted",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

今天发现：
```
~►go install gb0.dev/g/cli@latest
go: downloading gb0.dev/g/cli v0.0.0-20260304133416-1beb40b94c92
go: gb0.dev/g/cli@latest: version constraints conflict:
        gb0.dev/g/cli@v0.0.0-20260304133416-1beb40b94c92: parsing go.mod:
        module declares its path as: git.gay/gb/gb
                but was required as: gb0.dev/g/cli
```

继改仓库的名称之后，我又得改项目结构了，为了一个 go install 的二进制名字，太不容易了

以及我在想要不要往 pypi 或者 npm 扔一份

{{< /portal-status >}}
