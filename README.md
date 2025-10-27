# Python OAuth2 登录示例

使用 FastAPI + Jinja2 模板引擎实现的 GitHub 和 Google OAuth2 登录示例。

## 功能特性

- ✅ GitHub OAuth2 登录
- ✅ Google OAuth2 登录
- ✅ 美观的 UI 界面
- ✅ Session 会话管理
- ✅ 用户信息展示

## 技术栈

- **FastAPI** - 现代化的 Python Web 框架
- **Jinja2** - 模板引擎
- **Authlib** - OAuth 客户端库
- **Uvicorn** - ASGI 服务器

## 快速开始

### 1. 安装依赖

```bash
uv sync
```

### 2. 配置 OAuth 应用

#### GitHub OAuth App

1. 访问 [GitHub Developer Settings](https://github.com/settings/developers)
2. 点击 "New OAuth App"
3. 填写信息：
   - Application name: `OAuth2 Example`
   - Homepage URL: `http://localhost:8000`
   - Authorization callback URL: `http://localhost:8000/auth/callback/github`
4. 创建后获取 `Client ID` 和 `Client Secret`

#### Google OAuth Client

1. 访问 [Google Cloud Console](https://console.cloud.google.com/apis/credentials)
2. 创建新项目或选择现有项目
3. 启用 "Google+ API"
4. 创建 OAuth 2.0 客户端 ID：
   - 应用类型：Web 应用
   - 已授权的重定向 URI: `http://localhost:8000/auth/callback/google`
5. 获取 `Client ID` 和 `Client Secret`

### 3. 配置环境变量

复制 `.env.example` 为 `.env` 并填入你的配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```env
SECRET_KEY=your-random-secret-key

GITHUB_CLIENT_ID=your_github_client_id
GITHUB_CLIENT_SECRET=your_github_client_secret

GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret

REDIRECT_URI=http://localhost:8000/auth/callback
```

### 4. 运行应用

```bash
uv run python main.py
```

或使用 uvicorn：

```bash
uv run uvicorn main:app --reload
```

### 5. 访问应用

打开浏览器访问：http://localhost:8000

## 项目结构

```
.
├── main.py              # 主应用文件
├── config.py            # 配置文件
├── oauth_providers.py   # OAuth 提供商配置
├── models.py            # 数据模型
├── templates/           # HTML 模板
│   ├── base.html       # 基础模板
│   ├── index.html      # 首页
│   └── profile.html    # 用户信息页
├── .env                 # 环境变量（需自行创建）
├── .env.example         # 环境变量示例
└── README.md            # 说明文档
```

## OAuth2 登录流程

```mermaid
sequenceDiagram
    actor User as 用户
    participant Browser as 浏览器
    participant App as FastAPI 应用
    participant GitHub as GitHub OAuth
    participant API as GitHub API

    User->>Browser: 1. 访问首页
    Browser->>App: GET /
    App->>Browser: 返回登录页面

    User->>Browser: 2. 点击 GitHub 登录
    Browser->>App: GET /auth/login/github

    Note over App: 生成回调地址<br/>request.url_for('auth_callback')
    App->>App: 构造授权 URL
    App->>Browser: 302 重定向到 GitHub

    Browser->>GitHub: 3. 跳转到 GitHub 授权页
    Note over GitHub: 显示授权确认页面<br/>请求 scope: user:email

    User->>GitHub: 4. 点击授权
    GitHub->>GitHub: 生成授权码 (code)
    GitHub->>Browser: 302 重定向到回调地址<br/>?code=xxx&state=xxx

    Browser->>App: 5. GET /auth/callback/github?code=xxx
    App->>GitHub: 6. 用 code 换取 access_token
    GitHub->>App: 返回 access_token

    App->>API: 7. 请求用户信息<br/>GET /user (带 token)
    API->>App: 返回用户数据<br/>{login, email, avatar_url}

    Note over App: 创建 UserInfo 对象<br/>存入 Session
    App->>App: 8. 保存用户信息到 Session
    App->>Browser: 302 重定向到首页

    Browser->>App: GET /
    App->>Browser: 9. 返回用户信息页面
    User->>Browser: 看到个人信息
```
## API 端点

- `GET /` - 首页/用户信息页
- `GET /auth/login/{provider}` - 发起 OAuth 登录（provider: github 或 google）
- `GET /auth/callback/{provider}` - OAuth 回调处理
- `GET /auth/logout` - 退出登录

## 注意事项

1. 生产环境请使用强随机字符串作为 `SECRET_KEY`
2. 确保回调 URL 与 OAuth 应用配置一致
3. 使用 HTTPS 部署到生产环境
4. 妥善保管 Client Secret，不要提交到版本控制

## 许可证

MIT
