from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
from app.routers.spotify.client import SpotifyAuthError
from app.routers.spotify.client import SpotifyClientManager

router = APIRouter(prefix="/spotify")
client_manager = SpotifyClientManager()


@router.get("/")
def home():
    return "Hello World."

@router.get("/login")
def login():
    auth_url = client_manager.get_login_url()
    return RedirectResponse(auth_url)

@router.get("/callback")
def callback(request: Request):
    code = request.query_params.get("code")
    if not code:
        return {"error": "No code provided"}

    token_info = client_manager.sp_oauth.get_access_token(code)
    client_manager.set_tokens(token_info["access_token"], token_info["refresh_token"])

    return {"access_token": token_info["access_token"]}

@router.get("/me")
def me():
    try:
        return client_manager.get_current_user()
    except SpotifyAuthError:
        return RedirectResponse("/spotify/login")