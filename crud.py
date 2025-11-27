from sqlalchemy.orm import Session
from database import Article
from schemas import ArticleCreate, ArticleUpdate
from datetime import datetime


def get_article(db: Session, article_id: int):
    """Get a single article by ID"""
    return db.query(Article).filter(Article.id == article_id).first()


def get_articles(db: Session, skip: int = 0, limit: int = 100):
    """Get all articles with pagination"""
    return db.query(Article).offset(skip).limit(limit).all()


def create_article(db: Session, article: ArticleCreate, image_url: str = None, video_url: str = None):
    """Create a new article"""
    db_article = Article(
        title=article.title,
        content=article.content,
        author=article.author,
        image_url=image_url,
        video_url=video_url
    )
    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    return db_article


def update_article(db: Session, article_id: int, article: ArticleUpdate):
    """Update an existing article"""
    db_article = db.query(Article).filter(Article.id == article_id).first()
    if db_article:
        update_data = article.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_article, field, value)
        db_article.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_article)
    return db_article


def delete_article(db: Session, article_id: int):
    """Delete an article"""
    db_article = db.query(Article).filter(Article.id == article_id).first()
    if db_article:
        db.delete(db_article)
        db.commit()
    return db_article


def update_article_image(db: Session, article_id: int, image_url: str):
    """Update article image"""
    db_article = db.query(Article).filter(Article.id == article_id).first()
    if db_article:
        db_article.image_url = image_url
        db_article.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_article)
    return db_article


def update_article_video(db: Session, article_id: int, video_url: str):
    """Update article video"""
    db_article = db.query(Article).filter(Article.id == article_id).first()
    if db_article:
        db_article.video_url = video_url
        db_article.updated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_article)
    return db_article
