{
  "title": "目前新的个人首页已经上线了，不过一些因为 SPA 导致的有些组件（比如头像的状态和博文列表）不会加载或者行为不一的问题还是没有得到完全解决…… …",
  "date": "2026-01-27T07:59:47.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "B2hhizC9fv7xjUyTGC",
    "url": "https://portal.gb0.dev/notice/B2hhizC9fv7xjUyTGC",
    "visibility": "public",
    "spoiler": "",
    "sensitive": false,
    "attachments": [],
    "poll": []
  }
}

{{< portal-status >}}

目前新的个人首页已经上线了，不过一些因为 SPA 导致的有些组件（比如头像的状态和博文列表）不会加载或者行为不一的问题还是没有得到完全解决......

https://gb0.dev

现在虽然是使用了 `getCachedData` ，它在一开始请求的是首页的时候十分好用...而且还有切换页面的速度加成（bushi

但是从别的地方切换回来还是会导致客户端再次请求然后将结果渲染到组件上，然后开头说的这两个组件就又炸了

我感觉要完全解决这个问题，要么想办法把客户端的 SPA 关掉，让每次请求都刷新一次页面，也就是从服务端再请求一次，要么单独写一个 API endpoint 给它，然后上一个缓存防止请求 github 的 api 的 token 被刷爆...~~或者滥用一圈 `useState` 也行~~

我感觉我到现在还没完全弄明白 Nuxt 这套东西的运作机制，跟之前写 Astro 相比要复杂得多...

{{< /portal-status >}}
