import os
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

load_dotenv()

class SpotifyClientManager:
    def __init__(self, access_token=None, refresh_token=None):
        self.client_id = os.getenv("SPOTIFY_CLIENT_ID")
        self.client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
        self.redirect_uri = os.getenv("SPOTIFY_REDIRECT_URI")

        self.sp_oauth = SpotifyOAuth(
            client_id=self.client_id,
            client_secret=self.client_secret,
            redirect_uri=self.redirect_uri,
            scope="user-library-read playlist-modify-private"
        )
        self.access_token = access_token
        self.refresh_token = refresh_token
        self.sp = Spotify(auth=self.access_token) if self.access_token else None

    def set_tokens(self, access_token, refresh_token):
        self.access_token = access_token
        self.refresh_token = refresh_token
        self.sp = Spotify(auth=self.access_token)

    def refresh_access(self):
        token_info = self.sp_oauth.refresh_access_token(self.refresh_token)
        self.set_tokens(token_info["access_token"], token_info["refresh_token"])
        return token_info
    
    def get_login_url(self):
        return self.sp_oauth.get_authorize_url()

    def ensure_authenticated(self):
        if not self.access_token or not self.sp:
            raise SpotifyAuthError("User is not authenticated. Please log in first.")

    def get_current_user(self):
        if not self.sp:
            raise Exception("Spotify client not initialized")
        return self.sp.current_user()
    
class SpotifyAuthError(Exception):
    """Raised when Spotify client is not authenticated"""
    pass