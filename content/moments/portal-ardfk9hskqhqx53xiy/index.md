{
  "title": "在 caddyfile 里，handle 里面再套一层 handle_error 似乎是不可行的 那我怎么从 caddy 的层面去改已经有反代服…",
  "date": "2025-02-17T14:51:48.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "ArDFk9hSkqHqX53Xiy",
    "url": "https://portal.gb0.dev/notice/ArDFk9hSkqHqX53Xiy",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

在 caddyfile 里，handle 里面再套一层 handle_error 似乎是不可行的

那我怎么从 caddy 的层面去改已经有反代服务在跑的路径下面的错误页面呢 :neofox_think_googly:

已知我相应的配置像下面这种：
```
:80 { 
handle /media/* { reverse_proxy 127.0.0.1:6060  } # 要改错误返回的部分
handle /* {
    redir https://www.youtube.com/watch?v=dQw4w9WgxcQ permanent
}
```

{{< /portal-status >}}
