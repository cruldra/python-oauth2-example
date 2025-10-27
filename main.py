from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware
from authlib.integrations.starlette_client import OAuthError

from config import settings
from oauth_providers import oauth
from models import UserInfo

app = FastAPI(title="OAuth2 登录示例")

app.add_middleware(ProxyHeadersMiddleware, trusted_hosts="*")
app.add_middleware(SessionMiddleware, secret_key=settings.secret_key)

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    user = request.session.get('user')
    if user:
        return templates.TemplateResponse("profile.html", {"request": request, "user": user})
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/auth/login/{provider}")
async def login(request: Request, provider: str):
    redirect_uri = request.url_for('auth_callback', provider=provider)
    return await oauth.create_client(provider).authorize_redirect(request, redirect_uri)


@app.get("/auth/callback/{provider}")
async def auth_callback(request: Request, provider: str):
    client = oauth.create_client(provider)
    token = await client.authorize_access_token(request)

    if provider == 'github':
        resp = await client.get('user', token=token)
        profile = resp.json()
        user_info = UserInfo(
            provider='GitHub',
            name=profile.get('login') or '',
            email=profile.get('email') or '',
            avatar=profile.get('avatar_url') or '',
            raw_data=profile
        )
    elif provider == 'google':
        user_data = token.get('userinfo')
        user_info = UserInfo(
            provider='Google',
            name=user_data.get('name') or '',
            email=user_data.get('email') or '',
            avatar=user_data.get('picture') or '',
            raw_data=user_data
        )
    elif provider == 'qq':
        openid_resp = await client.get('oauth2.0/me', token=token)
        openid_data = openid_resp.text
        import re
        openid_match = re.search(r'"openid":"([^"]+)"', openid_data)
        openid = openid_match.group(1) if openid_match else ''

        user_resp = await client.get(
            f'user/get_user_info?access_token={token["access_token"]}&oauth_consumer_key={client.client_id}&openid={openid}',
            token=token
        )
        profile = user_resp.json()
        user_info = UserInfo(
            provider='QQ',
            name=profile.get('nickname') or '',
            email='',
            avatar=profile.get('figureurl_qq_2') or profile.get('figureurl_qq_1') or '',
            raw_data=profile
        )
    elif provider == 'linkedin':
        user_resp = await client.get('userinfo', token=token)
        profile = user_resp.json()
        user_info = UserInfo(
            provider='LinkedIn',
            name=profile.get('name') or '',
            email=profile.get('email') or '',
            avatar=profile.get('picture') or '',
            raw_data=profile
        )
    elif provider == 'wechat':
        user_resp = await client.get(
            f'sns/userinfo?access_token={token["access_token"]}&openid={token.get("openid", "")}',
            token=token
        )
        profile = user_resp.json()
        user_info = UserInfo(
            provider='微信',
            name=profile.get('nickname') or '',
            email='',
            avatar=profile.get('headimgurl') or '',
            raw_data=profile
        )
    elif provider == 'weibo':
        uid = token.get('uid', '')
        user_resp = await client.get(f'users/show.json?uid={uid}', token=token)
        profile = user_resp.json()
        user_info = UserInfo(
            provider='微博',
            name=profile.get('screen_name') or '',
            email='',
            avatar=profile.get('avatar_large') or profile.get('avatar_hd') or '',
            raw_data=profile
        )
    elif provider == 'dingtalk':
        user_resp = await client.get('sns/getuserinfo', token=token)
        profile = user_resp.json()
        user_data = profile.get('user_info', {})
        user_info = UserInfo(
            provider='钉钉',
            name=user_data.get('nick') or '',
            email='',
            avatar='',
            raw_data=profile
        )
    else:
        return RedirectResponse(url='/')

    request.session['user'] = user_info.model_dump()
    return RedirectResponse(url='/')


@app.get("/auth/logout")
async def logout(request: Request):
    request.session.pop('user', None)
    return RedirectResponse(url='/')


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
