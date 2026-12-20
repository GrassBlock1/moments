{
  "title": "akkoma 外部 oauth 踩坑",
  "date": "2025-06-09T15:20:38.000Z",
  "type": "portal",
  "top": 0,
  "portal": {
    "id": "AuxRrc88e9xQhCvdFg",
    "url": "https://portal.gb0.dev/notice/AuxRrc88e9xQhCvdFg",
    "visibility": "public",
    "spoiler": "akkoma 外部 oauth 踩坑",
    "sensitive": true,
    "attachments": [],
    "poll": []
  },
  "summary": "akkoma 外部 oauth 踩坑"
}

{{< portal-status >}}

如果恰好有一个 zitadel 实例，这两个配置在 akkoma 不会起作用
```
config :ueberauth, Ueberauth,
  providers: [
    oidc: { Ueberauth.Strategy.Oidcc, 
      issuer: "https://sso.gb0.dev",
      scopes: ["openid", "profile", "email"],
      client_id: System.get_env("OID_CLIENT_ID"),
      client_secret: System.get_env("OID_CLIENT_SECRET"),
      callback_path: "/auth/oidc/callback",
      uid_field: :email
     }
  ]
```
这个会跳转到 /oauth/oidc 并返回 503
```
keycloak_url = "https://sso.gb0.dev"

config :ueberauth, Ueberauth.Strategy.Keycloak.OAuth,
  client_id: System.get_env("OID_CLIENT_ID"),
  client_secret: System.get_env("OID_CLIENT_SECRET"),
  site: keycloak_url,
  authorize_url: "#{keycloak_url}/oauth/v2/authorize",
  token_url: "#{keycloak_url}/oauth/v2/token",
  userinfo_url: "#{keycloak_url}/oidc/v1/userinfo",
  token_method: :post 
```
这个会直接跳转到首页(/)，（追记：在尝试重新登录时显示 `Unsupported OAuth provider`）

这俩最邪门的是我查不到相关的日志，我都把日志级别调到 debug 了，明天有空了开个帖子问

{{< /portal-status >}}
