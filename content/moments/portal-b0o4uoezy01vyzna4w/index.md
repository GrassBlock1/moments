{
  "title": "https://blog.cloudflare.com/18-november-2025-outage/ 为什么 cf 死了: 简而言之, 他们…",
  "date": "2025-11-19T01:01:12.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B0O4uoEzy01vyzNa4W",
    "url": "https://portal.gb0.dev/notice/B0O4uoEzy01vyzNa4W",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

https://blog.cloudflare.com/18-november-2025-outage/

> 为什么 cf 死了: 简而言之, 他们没有修复 FL2 里的 Result::unwrap() , 在一个上游 ClickHouse 数据库更改中过大的配置文件撞了 FL2 里写的上限然后 panic 了

🤔 rust 背一部分的锅，开发者写的 unwrap 背大锅

这个故事告诉我们非必要不使用 unwrap（
 
但归根到底还是数据库改动了，但是影响到的服务的代码没有完全改动

像[隔壁某个前端狐狐直接把问题归到 Rust 上](https://t.me/SukkaChannel/1033)还是太极端了.jpg

叠甲：我对 Rust 的经验不够丰富，只了解一些皮毛，unwrap 函数的用途也是现从网上查的

{{< /portal-status >}}
