{
  "title": "运维事故：不要轻易去尝试把 varnish 和 akkoma 放在一起用 podman 跑，然后把 akkoma 指定为 varnish 的 b…",
  "date": "2024-10-15T03:11:29.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "An1918jcXuUk36l0Oe",
    "url": "https://portal.gb0.dev/notice/An1918jcXuUk36l0Oe",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

运维事故：不要轻易去尝试把 varnish 和 akkoma 放在一起用 podman 跑，然后把 `akkoma` 指定为 varnish 的 backend 的 host，一旦哪天 podman 想起来把这个 host 分配好几个 ip，varnish 就起不来了（

{{< /portal-status >}}
