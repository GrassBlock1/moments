{
  "title": "@xwyqi 我尝试用官方的镜像用 podman-compose 部署，起初用 SQLite 作为数据库提示无法打开数据库，后来用 Postgr…",
  "date": "2024-12-06T15:15:46.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "AolyNFOTrpxqlUoJeK",
    "url": "https://portal.gb0.dev/notice/AolyNFOTrpxqlUoJeK",
    "visibility": "unlisted",
    "spoiler": "",
    "sensitive": false,
    "attachments": [
      {
        "file": "attachment-1.png",
        "type": "image",
        "description": "附件 1",
        "url": "https://objects.portal.gb0.dev/media/2f61cc75cb88ca76601e552d55ee022799f19d4e7baf57c4eff80ab463ccc927.png"
      }
    ],
    "poll": []
  }
}

{{< portal-status >}}

@xwyqi@fedi.xwyqi.org 我尝试用官方的镜像用 podman-compose 部署，起初用 SQLite 作为数据库提示无法打开数据库，后来用 Postgres 跑起来了，但是上传媒体的时候返回 422，上后台看日志显示 mkdir 的操作 permission denied（如图）：

{{< /portal-status >}}
