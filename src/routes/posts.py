from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..dependencies import get_db

router = APIRouter(prefix="/api/posts", tags=["Posts"])

@router.post("/", response_model=schemas.PostResponse)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    return crud.create_post(db, post, user_id=1)  # TEMP: static user

@router.get("/", response_model=list[schemas.PostResponse])
def read_posts(db: Session = Depends(get_db)):
    return crud.get_posts(db)

@router.post("/{id}/like")
def like_post(id: int, db: Session = Depends(get_db)):
    return crud.like_post(db, id, user_id=1)

@router.post("/{id}/comment", response_model=schemas.CommentResponse)
def comment_post(id: int, comment: schemas.CommentCreate, db: Session = Depends(get_db)):
    return crud.add_comment(db, id, user_id=1, comment=comment)

@router.get("/{id}/comments", response_model=list[schemas.CommentResponse])
def get_post_comments(id: int, db: Session = Depends(get_db)):
    return crud.get_comments(db, id)
