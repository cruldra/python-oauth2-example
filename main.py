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
