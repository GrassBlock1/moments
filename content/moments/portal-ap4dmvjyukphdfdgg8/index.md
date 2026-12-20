{
  "title": "今天受部署 sharkey 出现的同样的问题的启发在容器里手动改了一下权限，成功解决附件无法上传的问题，应该是可以用了。 大概在 compose…",
  "date": "2024-12-15T15:19:55.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "Ap4dMvjYUkpHDFdGG8",
    "url": "https://portal.gb0.dev/notice/Ap4dMvjYUkpHDFdGG8",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [
      {
        "file": "attachment-1.png",
        "type": "image",
        "description": "附件 1",
        "url": "https://objects.portal.gb0.dev/media/f81aa49f1f728bd3b1232caccbe3eceaab4fe9b128bc1877d31bd6b3c84a7daf.png"
      }
    ],
    "poll": []
  }
}

{{< portal-status >}}

今天受部署 sharkey 出现的同样的问题的启发在容器里手动改了一下权限，成功解决附件无法上传的问题，应该是可以用了。

大概在 compose 所在的目录里面跑

```shell
podman-compose exec --user=root gotosocial chown -R $USER:$gid /gotosocial/storage
```

就可以了。

{{< /portal-status >}}
