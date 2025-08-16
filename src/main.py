from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from .routes import users, posts
from .database import Base, engine
from . import models

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Backend Intern CRUD API",
    description="FastAPI project for blog CRUD with likes, comments, and authentication.",
    version="1.0.0"
)

@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")

app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(posts.router, prefix="/api/posts", tags=["Posts"])
