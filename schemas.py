from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Pydantic models for request/response validation


class ArticleBase(BaseModel):
    title: str
    content: str
    author: str


class ArticleCreate(ArticleBase):
    pass


class ArticleUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    author: Optional[str] = None


class Article(ArticleBase):
    id: int
    image_url: Optional[str] = None
    video_url: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
