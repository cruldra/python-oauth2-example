from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    secret_key: str = Field(default="your-secret-key-change-in-production", description="应用密钥")

    github_client_id: str = Field(default="", description="GitHub OAuth App Client ID")
    github_client_secret: str = Field(default="", description="GitHub OAuth App Client Secret")

    google_client_id: str = Field(default="", description="Google OAuth Client ID")
    google_client_secret: str = Field(default="", description="Google OAuth Client Secret")

    qq_client_id: str = Field(default="", description="QQ OAuth App ID")
    qq_client_secret: str = Field(default="", description="QQ OAuth App Key")

    linkedin_client_id: str = Field(default="", description="LinkedIn OAuth Client ID")
    linkedin_client_secret: str = Field(default="", description="LinkedIn OAuth Client Secret")

    wechat_client_id: str = Field(default="", description="微信开放平台 AppID")
    wechat_client_secret: str = Field(default="", description="微信开放平台 AppSecret")

    weibo_client_id: str = Field(default="", description="微博 App Key")
    weibo_client_secret: str = Field(default="", description="微博 App Secret")

    dingtalk_client_id: str = Field(default="", description="钉钉 AppKey")
    dingtalk_client_secret: str = Field(default="", description="钉钉 AppSecret")

    class Config:
        env_file = ".env"


settings = Settings()

