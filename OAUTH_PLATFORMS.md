# OAuth 平台配置指南

本文档详细说明如何在各个平台创建 OAuth 应用并获取凭据。

## 📋 支持的平台

- ✅ GitHub
- ✅ Google
- ✅ QQ
- ✅ LinkedIn
- ✅ 微信
- ✅ 微博
- ✅ 钉钉

---

## 1. GitHub OAuth App

### 创建步骤

1. 访问 [GitHub Developer Settings](https://github.com/settings/developers)
2. 点击 **"New OAuth App"**
3. 填写应用信息：
   - **Application name**: `OAuth2 Example`（或你的应用名称）
   - **Homepage URL**: `https://your-domain.com`
   - **Authorization callback URL**: `https://your-domain.com/auth/callback/github`
4. 点击 **"Register application"**
5. 获取 **Client ID** 和 **Client Secret**

### 环境变量配置

```env
GITHUB_CLIENT_ID=你的Client_ID
GITHUB_CLIENT_SECRET=你的Client_Secret
```

---

## 2. Google OAuth Client

### 创建步骤

1. 访问 [Google Cloud Console](https://console.cloud.google.com/apis/credentials)
2. 创建新项目或选择现有项目
3. 启用 **Google+ API** 或 **Google Identity**
4. 创建 **OAuth 2.0 客户端 ID**：
   - 应用类型：**Web 应用**
   - 已授权的重定向 URI: `https://your-domain.com/auth/callback/google`
5. 获取 **Client ID** 和 **Client Secret**

### 环境变量配置

```env
GOOGLE_CLIENT_ID=你的Client_ID
GOOGLE_CLIENT_SECRET=你的Client_Secret
```

---

## 3. QQ 互联

### 创建步骤

1. 访问 [QQ 互联管理中心](https://connect.qq.com/manage.html)
2. 注册成为开发者（需要实名认证）
3. 创建网站应用
4. 填写应用信息：
   - **网站名称**: 你的网站名称
   - **网站地址**: `https://your-domain.com`
   - **网站备案号**: 如果有备案号需填写
   - **回调地址**: `https://your-domain.com/auth/callback/qq`
5. 等待审核通过
6. 获取 **APP ID** 和 **APP Key**

### 环境变量配置

```env
QQ_CLIENT_ID=你的APP_ID
QQ_CLIENT_SECRET=你的APP_Key
```

### 注意事项

- QQ 互联需要网站备案（中国大陆）
- 审核时间通常为 1-3 个工作日
- 回调地址必须与申请时填写的一致

---

## 4. LinkedIn

### 创建步骤

1. 访问 [LinkedIn Developers](https://www.linkedin.com/developers/apps)
2. 点击 **"Create app"**
3. 填写应用信息：
   - **App name**: 你的应用名称
   - **LinkedIn Page**: 选择或创建公司页面
   - **App logo**: 上传应用图标
4. 在 **Auth** 标签页添加：
   - **Redirect URLs**: `https://your-domain.com/auth/callback/linkedin`
5. 在 **Products** 标签页请求 **Sign In with LinkedIn using OpenID Connect**
6. 获取 **Client ID** 和 **Client Secret**

### 环境变量配置

```env
LINKEDIN_CLIENT_ID=你的Client_ID
LINKEDIN_CLIENT_SECRET=你的Client_Secret
```

---

## 5. 微信开放平台

### 创建步骤

1. 访问 [微信开放平台](https://open.weixin.qq.com/)
2. 注册开发者账号（需要企业认证，费用 300 元/年）
3. 创建 **网站应用**
4. 填写应用信息：
   - **应用名称**: 你的应用名称
   - **应用简介**: 应用描述
   - **应用官网**: `https://your-domain.com`
   - **授权回调域**: `your-domain.com`（不需要 https:// 前缀）
5. 等待审核通过（通常 1-7 个工作日）
6. 获取 **AppID** 和 **AppSecret**

### 环境变量配置

```env
WECHAT_CLIENT_ID=你的AppID
WECHAT_CLIENT_SECRET=你的AppSecret
```

### 注意事项

- 需要企业认证，个人无法申请
- 回调域填写时不需要协议和路径，只填域名
- 实际回调地址：`https://your-domain.com/auth/callback/wechat`

---

## 6. 微博开放平台

### 创建步骤

1. 访问 [微博开放平台](https://open.weibo.com/apps)
2. 注册开发者账号
3. 创建 **网站接入** 应用
4. 填写应用信息：
   - **应用名称**: 你的应用名称
   - **应用地址**: `https://your-domain.com`
   - **应用简介**: 应用描述
5. 在 **高级信息** 中设置：
   - **授权回调页**: `https://your-domain.com/auth/callback/weibo`
6. 获取 **App Key** 和 **App Secret**

### 环境变量配置

```env
WEIBO_CLIENT_ID=你的App_Key
WEIBO_CLIENT_SECRET=你的App_Secret
```

### 注意事项

- 应用需要审核才能获取用户邮箱等敏感信息
- 测试阶段可以添加测试账号

---

## 7. 钉钉开放平台

### 创建步骤

1. 访问 [钉钉开放平台](https://open-dev.dingtalk.com/)
2. 注册开发者账号
3. 创建 **第三方企业应用** 或 **第三方个人应用**
4. 填写应用信息：
   - **应用名称**: 你的应用名称
   - **应用描述**: 应用描述
   - **应用图标**: 上传图标
5. 在 **开发配置** 中设置：
   - **登录与分享** - **回调域名**: `your-domain.com`
6. 获取 **AppKey** 和 **AppSecret**

### 环境变量配置

```env
DINGTALK_CLIENT_ID=你的AppKey
DINGTALK_CLIENT_SECRET=你的AppSecret
```

### 注意事项

- 钉钉扫码登录需要企业认证
- 回调域名只填写域名，不包括协议和路径

---

## 🔧 本地开发配置

### 使用 localhost

大部分平台在开发阶段支持 `http://localhost:8000` 作为回调地址：

```
GitHub: http://localhost:8000/auth/callback/github
Google: http://localhost:8000/auth/callback/google
LinkedIn: http://localhost:8000/auth/callback/linkedin
```

### 使用 FRP 内网穿透

如果需要使用公网域名测试（如微信、QQ 等平台要求），可以使用 FRP：

1. 配置 FRP 客户端（参考 `frpc.example.toml`）
2. 设置代理头：
   ```toml
   [proxies.requestHeaders]
   set = [
       "X-Forwarded-Proto: https",
       "X-Forwarded-Host: your-domain.com"
   ]
   ```
3. 在各平台配置回调地址为：`https://your-domain.com/auth/callback/{provider}`

---

## 📝 配置检查清单

在启动应用前，请确保：

- [ ] 已在对应平台创建 OAuth 应用
- [ ] 已获取 Client ID 和 Client Secret
- [ ] 已正确配置回调地址
- [ ] 已将凭据填入 `.env` 文件
- [ ] 回调地址格式正确（注意协议、域名、路径）
- [ ] 如使用 FRP，已配置代理头

---

## ⚠️ 安全提示

1. **不要将 `.env` 文件提交到版本控制**
2. **定期更换 Client Secret**
3. **生产环境使用 HTTPS**
4. **限制 OAuth 应用的权限范围**
5. **妥善保管所有密钥**

---

## 🆘 常见问题

### Q: 回调地址不匹配怎么办？

A: 检查以下几点：
- 协议是否一致（http vs https）
- 域名是否完全匹配
- 路径是否正确（包括 `/auth/callback/{provider}`）
- 如使用 FRP，检查代理头配置

### Q: 为什么获取不到用户邮箱？

A: 可能原因：
- 用户未公开邮箱（GitHub）
- 未申请邮箱权限（微博）
- Scope 配置不正确

### Q: 本地开发如何测试微信登录？

A: 微信要求使用已备案的域名，建议：
- 使用 FRP 内网穿透
- 或在服务器上部署测试环境

---

## 📚 参考文档

- [GitHub OAuth 文档](https://docs.github.com/en/developers/apps/building-oauth-apps)
- [Google OAuth 文档](https://developers.google.com/identity/protocols/oauth2)
- [QQ 互联文档](https://wiki.connect.qq.com/)
- [LinkedIn OAuth 文档](https://learn.microsoft.com/en-us/linkedin/shared/authentication/authentication)
- [微信开放平台文档](https://developers.weixin.qq.com/doc/oplatform/Website_App/WeChat_Login/Wechat_Login.html)
- [微博 OAuth 文档](https://open.weibo.com/wiki/授权机制说明)
- [钉钉开放平台文档](https://open.dingtalk.com/document/orgapp/tutorial-obtaining-user-personal-information)

