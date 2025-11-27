from fastapi import FastAPI, Depends, HTTPException, status, File, UploadFile, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List, Optional
import crud
import schemas
from database import get_db
import os
import shutil
import uuid
from PIL import Image

# Create FastAPI app
app = FastAPI(
    title="Article CRUD API",
    description="A simple CRUD API for managing articles with image upload",
    version="1.0.0"
)

# Create uploads directory if it doesn't exist
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Mount static files
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

# Allowed image extensions
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"}

# Allowed video extensions
ALLOWED_VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv", ".webm", ".flv", ".wmv"}

def validate_image_file(file: UploadFile) -> bool:
    """Validate if uploaded file is an image"""
    if not file.filename:
        return False
    
    file_extension = os.path.splitext(file.filename.lower())[1]
    return file_extension in ALLOWED_EXTENSIONS

def validate_video_file(file: UploadFile) -> bool:
    """Validate if uploaded file is a video"""
    if not file.filename:
        return False
    
    file_extension = os.path.splitext(file.filename.lower())[1]
    return file_extension in ALLOWED_VIDEO_EXTENSIONS

async def save_upload_file(file: UploadFile) -> str:
    """Save uploaded file and return the file path"""
    # Generate unique filename
    file_extension = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    
    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Optimize image size (optional) - only for images
    if file_extension.lower() in ALLOWED_EXTENSIONS:
        try:
            with Image.open(file_path) as img:
                # Resize if too large (max 1200px width)
                if img.width > 1200:
                    ratio = 1200 / img.width
                    new_height = int(img.height * ratio)
                    img = img.resize((1200, new_height), Image.Resampling.LANCZOS)
                    img.save(file_path, optimize=True, quality=85)
        except Exception:
            # If image processing fails, keep original file
            pass
    
    return f"/uploads/{unique_filename}"


@app.get("/")
def read_root():
    """Root endpoint"""
    return {"message": "Welcome to Article CRUD API"}


@app.post("/articles/", response_model=schemas.Article, status_code=status.HTTP_201_CREATED)
def create_article(article: schemas.ArticleCreate, db: Session = Depends(get_db)):
    """Create a new article"""
    return crud.create_article(db=db, article=article)


@app.post("/articles/with-image/", response_model=schemas.Article, status_code=status.HTTP_201_CREATED)
async def create_article_with_image(
    title: str = Form(...),
    content: str = Form(...),
    author: str = Form(...),
    image: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    """Create a new article with optional image upload"""
    image_url = None
    
    if image:
        if not validate_image_file(image):
            raise HTTPException(
                status_code=400, 
                detail="Invalid file type. Only image files are allowed."
            )
        
        try:
            image_url = await save_upload_file(image)
        except Exception as e:
            raise HTTPException(
                status_code=500, 
                detail=f"Failed to save image: {str(e)}"
            )
    
    article_data = schemas.ArticleCreate(title=title, content=content, author=author)
    return crud.create_article(db=db, article=article_data, image_url=image_url)


@app.get("/articles/", response_model=List[schemas.Article])
def read_articles(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all articles with optional pagination"""
    articles = crud.get_articles(db, skip=skip, limit=limit)
    return articles


@app.get("/articles/{article_id}", response_model=schemas.Article)
def read_article(article_id: int, db: Session = Depends(get_db)):
    """Get a specific article by ID"""
    db_article = crud.get_article(db, article_id=article_id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article not found")
    return db_article


@app.put("/articles/{article_id}", response_model=schemas.Article)
def update_article(article_id: int, article: schemas.ArticleUpdate, db: Session = Depends(get_db)):
    """Update an existing article"""
    db_article = crud.update_article(
        db, article_id=article_id, article=article)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article not found")
    return db_article


@app.delete("/articles/{article_id}", response_model=schemas.Article)
def delete_article(article_id: int, db: Session = Depends(get_db)):
    """Delete an article"""
    db_article = crud.delete_article(db, article_id=article_id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Delete associated image file if exists
    if db_article.image_url:
        try:
            image_path = db_article.image_url.replace("/uploads/", "uploads/")
            if os.path.exists(image_path):
                os.remove(image_path)
        except Exception:
            pass  # Don't fail if image deletion fails
    
    return db_article


@app.post("/articles/{article_id}/upload-image", response_model=schemas.Article)
async def upload_article_image(
    article_id: int,
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Upload or update image for an existing article"""
    # Check if article exists
    db_article = crud.get_article(db, article_id=article_id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Validate image file
    if not validate_image_file(image):
        raise HTTPException(
            status_code=400, 
            detail="Invalid file type. Only image files are allowed."
        )
    
    try:
        # Delete old image if exists
        if db_article.image_url:
            old_image_path = db_article.image_url.replace("/uploads/", "uploads/")
            if os.path.exists(old_image_path):
                os.remove(old_image_path)
        
        # Save new image
        image_url = await save_upload_file(image)
        
        # Update article with new image URL
        updated_article = crud.update_article_image(db, article_id=article_id, image_url=image_url)
        return updated_article
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to upload image: {str(e)}"
        )


@app.delete("/articles/{article_id}/image")
def delete_article_image(article_id: int, db: Session = Depends(get_db)):
    """Delete image from an article"""
    db_article = crud.get_article(db, article_id=article_id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article not found")
    
    if not db_article.image_url:
        raise HTTPException(status_code=404, detail="Article has no image")
    
    try:
        # Delete image file
        image_path = db_article.image_url.replace("/uploads/", "uploads/")
        if os.path.exists(image_path):
            os.remove(image_path)
        
        # Update article to remove image URL
        updated_article = crud.update_article_image(db, article_id=article_id, image_url=None)
        return {"message": "Image deleted successfully"}
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to delete image: {str(e)}"
        )


@app.post("/articles/{article_id}/upload-video", response_model=schemas.Article)
async def upload_article_video(
    article_id: int,
    video: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Upload or update video for an existing article"""
    # Check if article exists
    db_article = crud.get_article(db, article_id=article_id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article not found")
    
    # Validate video file
    if not validate_video_file(video):
        raise HTTPException(
            status_code=400, 
            detail="Invalid file type. Only video files are allowed (mp4, mov, avi, mkv, webm, flv, wmv)."
        )
    
    try:
        # Delete old video if exists
        if hasattr(db_article, 'video_url') and db_article.video_url:
            old_video_path = db_article.video_url.replace("/uploads/", "uploads/")
            if os.path.exists(old_video_path):
                os.remove(old_video_path)
        
        # Save new video
        video_url = await save_upload_file(video)
        
        # Update article with new video URL
        updated_article = crud.update_article_video(db, article_id=article_id, video_url=video_url)
        return updated_article
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to upload video: {str(e)}"
        )


@app.delete("/articles/{article_id}/video")
def delete_article_video(article_id: int, db: Session = Depends(get_db)):
    """Delete video from an article"""
    db_article = crud.get_article(db, article_id=article_id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article not found")
    
    if not hasattr(db_article, 'video_url') or not db_article.video_url:
        raise HTTPException(status_code=404, detail="Article has no video")
    
    try:
        # Delete video file
        video_path = db_article.video_url.replace("/uploads/", "uploads/")
        if os.path.exists(video_path):
            os.remove(video_path)
        
        # Update article to remove video URL
        updated_article = crud.update_article_video(db, article_id=article_id, video_url=None)
        return {"message": "Video deleted successfully"}
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to delete video: {str(e)}"
        )


@app.post("/articles/with-media/", response_model=schemas.Article, status_code=status.HTTP_201_CREATED)
async def create_article_with_media(
    title: str = Form(...),
    content: str = Form(...),
    author: str = Form(...),
    image: Optional[UploadFile] = File(None),
    video: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db)
):
    """Create a new article with optional image and/or video upload"""
    image_url = None
    video_url = None
    
    if image:
        if not validate_image_file(image):
            raise HTTPException(
                status_code=400, 
                detail="Invalid image file type. Only image files are allowed."
            )
        try:
            image_url = await save_upload_file(image)
        except Exception as e:
            raise HTTPException(
                status_code=500, 
                detail=f"Failed to save image: {str(e)}"
            )
    
    if video:
        if not validate_video_file(video):
            raise HTTPException(
                status_code=400, 
                detail="Invalid video file type. Only video files are allowed."
            )
        try:
            video_url = await save_upload_file(video)
        except Exception as e:
            raise HTTPException(
                status_code=500, 
                detail=f"Failed to save video: {str(e)}"
            )
    
    article_data = schemas.ArticleCreate(title=title, content=content, author=author)
    return crud.create_article(db=db, article=article_data, image_url=image_url, video_url=video_url)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
