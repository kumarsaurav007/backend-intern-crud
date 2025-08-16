from sqlalchemy.orm import Session
from . import models, schemas
from fastapi import HTTPException

# USER
def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(username=user.username, email=user.email, password=user.password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# POSTS
def create_post(db: Session, post: schemas.PostCreate, user_id: int):
    db_post = models.Post(**post.dict(), owner_id=user_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def get_posts(db: Session):
    return db.query(models.Post).all()

# LIKE
def like_post(db: Session, post_id: int, user_id: int):
    existing_like = db.query(models.Like).filter_by(post_id=post_id, user_id=user_id).first()
    if existing_like:
        raise HTTPException(status_code=400, detail="Already liked")
    new_like = models.Like(post_id=post_id, user_id=user_id)
    db.add(new_like)
    db.commit()
    return {"message": "Post liked"}

# COMMENT
def add_comment(db: Session, post_id: int, user_id: int, comment: schemas.CommentCreate):
    new_comment = models.Comment(post_id=post_id, user_id=user_id, text=comment.text)
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment

def get_comments(db: Session, post_id: int):
    return db.query(models.Comment).filter_by(post_id=post_id).all()
