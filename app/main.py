from fastapi import FastAPI
from app.routers.spotify import spotify_routes

app = FastAPI()

app.include_router(spotify_routes.router)