# 启动 FastAPI OAuth2 示例应用

Write-Host "正在启动 OAuth2 登录示例..." -ForegroundColor Green

# 检查 .env 文件是否存在
if (-not (Test-Path ".env")) {
    Write-Host "警告: .env 文件不存在，请先复制 .env.example 为 .env 并配置 OAuth 凭据" -ForegroundColor Yellow
    Write-Host "运行命令: Copy-Item .env.example .env" -ForegroundColor Cyan
    exit 1
}

# 启动应用
Write-Host "启动服务器在 http://localhost:8000" -ForegroundColor Cyan
uv run python main.py

