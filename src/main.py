import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from config import settings
from views import (
    badges,
    diary,
    events,
    feed,
    friends_mock,
    ingredients,
    posts,
    profile,
    recipes,
    users,
)

# Docs are off unless ENABLE_DOCS is set; hiding openapi.json too keeps the schema private
app = FastAPI(
    title="Pixel Eat API",
    version="0.1.0",
    docs_url="/docs" if settings.enable_docs else None,
    redoc_url="/redoc" if settings.enable_docs else None,
    openapi_url="/openapi.json" if settings.enable_docs else None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static image files
assets_path = os.path.join(os.path.dirname(__file__), "..", "assets", "images")
app.mount("/images", StaticFiles(directory=assets_path), name="images")

app.include_router(feed.router)
app.include_router(diary.router)
app.include_router(events.router)
app.include_router(recipes.router)
app.include_router(profile.router)
app.include_router(friends_mock.router)

# Real routers (auth required — keep as is)
app.include_router(posts.router)
app.include_router(users.router)
app.include_router(ingredients.router)
app.include_router(badges.router)


@app.get("/utils/health")
async def health():
    return {"status": "ok"}
