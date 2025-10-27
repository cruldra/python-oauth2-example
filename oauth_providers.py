from authlib.integrations.starlette_client import OAuth
from config import settings

oauth = OAuth()

oauth.register(
    name='github',
    client_id=settings.github_client_id,
    client_secret=settings.github_client_secret,
    access_token_url='https://github.com/login/oauth/access_token',
    access_token_params=None,
    authorize_url='https://github.com/login/oauth/authorize',
    authorize_params=None,
    api_base_url='https://api.github.com/',
    client_kwargs={'scope': 'user:email'},
)

oauth.register(
    name='google',
    client_id=settings.google_client_id,
    client_secret=settings.google_client_secret,
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'},
)

oauth.register(
    name='qq',
    client_id=settings.qq_client_id,
    client_secret=settings.qq_client_secret,
    access_token_url='https://graph.qq.com/oauth2.0/token',
    authorize_url='https://graph.qq.com/oauth2.0/authorize',
    api_base_url='https://graph.qq.com/',
    client_kwargs={'scope': 'get_user_info'},
)

oauth.register(
    name='linkedin',
    client_id=settings.linkedin_client_id,
    client_secret=settings.linkedin_client_secret,
    access_token_url='https://www.linkedin.com/oauth/v2/accessToken',
    authorize_url='https://www.linkedin.com/oauth/v2/authorization',
    api_base_url='https://api.linkedin.com/v2/',
    client_kwargs={'scope': 'openid profile email'},
)

oauth.register(
    name='wechat',
    client_id=settings.wechat_client_id,
    client_secret=settings.wechat_client_secret,
    access_token_url='https://api.weixin.qq.com/sns/oauth2/access_token',
    authorize_url='https://open.weixin.qq.com/connect/qrconnect',
    api_base_url='https://api.weixin.qq.com/',
    client_kwargs={'scope': 'snsapi_login'},
)

oauth.register(
    name='weibo',
    client_id=settings.weibo_client_id,
    client_secret=settings.weibo_client_secret,
    access_token_url='https://api.weibo.com/oauth2/access_token',
    authorize_url='https://api.weibo.com/oauth2/authorize',
    api_base_url='https://api.weibo.com/2/',
    client_kwargs={'scope': 'email'},
)

oauth.register(
    name='dingtalk',
    client_id=settings.dingtalk_client_id,
    client_secret=settings.dingtalk_client_secret,
    access_token_url='https://oapi.dingtalk.com/sns/gettoken',
    authorize_url='https://oapi.dingtalk.com/connect/qrconnect',
    api_base_url='https://oapi.dingtalk.com/',
    client_kwargs={'scope': 'snsapi_login'},
)

