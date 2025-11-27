# FastAPI Article CRUD Project with Image Upload

A simple CRUD (Create, Read, Update, Delete) API for managing articles using FastAPI and SQLite database, with image upload functionality.

## Features

- Create new articles with or without images
- Read all articles or a specific article
- Update existing articles
- Delete articles
- Upload images for articles (JPEG, PNG, GIF, BMP, WebP)
- Automatic image optimization and resizing
- SQLite database for data persistence
- Automatic API documentation with Swagger UI
- Static file serving for uploaded images

## Project Structure

```
python-fastapi-crud/
├── main.py          # FastAPI application and API endpoints
├── database.py      # Database configuration and models
├── schemas.py       # Pydantic models for request/response validation
├── crud.py          # Database operations
├── migrate_db.py    # Database migration script
├── test_images.py   # Test script for image upload functionality
├── requirements.txt # Python dependencies
├── uploads/         # Directory for uploaded images
└── README.md        # This file
```

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Run database migration (if upgrading from previous version):
```bash
python migrate_db.py
```

## Running the Application

1. Start the FastAPI server:
```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload
```

2. The API will be available at `http://localhost:8000`

3. Access the interactive API documentation at `http://localhost:8000/docs`

## API Endpoints

### Articles

- `GET /` - Root endpoint
- `POST /articles/` - Create a new article (JSON)
- `POST /articles/with-image/` - Create a new article with image upload (Form data)
- `GET /articles/` - Get all articles (with optional pagination)
- `GET /articles/{id}` - Get a specific article by ID
- `PUT /articles/{id}` - Update an existing article
- `DELETE /articles/{id}` - Delete an article
- `POST /articles/{id}/upload-image` - Upload/update image for an existing article
- `DELETE /articles/{id}/image` - Delete image from an article

### Static Files

- `GET /uploads/{filename}` - Access uploaded images

### Example Usage

#### Create an Article (JSON)
```bash
curl -X POST "http://localhost:8000/articles/" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "My First Article",
       "content": "This is the content of my first article.",
       "author": "John Doe"
     }'
```

#### Create an Article with Image (Form Data)
```bash
curl -X POST "http://localhost:8000/articles/with-image/" \
     -H "Content-Type: multipart/form-data" \
     -F "title=Article with Image" \
     -F "content=This article has an image attached." \
     -F "author=Jane Doe" \
     -F "image=@path/to/your/image.jpg"
```

#### Upload Image to Existing Article
```bash
curl -X POST "http://localhost:8000/articles/1/upload-image" \
     -H "Content-Type: multipart/form-data" \
     -F "image=@path/to/your/image.jpg"
```

#### Get All Articles
```bash
curl -X GET "http://localhost:8000/articles/"
```

#### Get a Specific Article
```bash
curl -X GET "http://localhost:8000/articles/1"
```

#### Update an Article
```bash
curl -X PUT "http://localhost:8000/articles/1" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Updated Article Title",
       "content": "Updated content."
     }'
```

#### Delete an Article
```bash
curl -X DELETE "http://localhost:8000/articles/1"
```

## Database

The application uses SQLite database (`articles.db`) which will be created automatically when you first run the application.

## Article Schema

```json
{
  "id": 1,
  "title": "Article Title",
  "content": "Article content here...",
  "author": "Author Name",
  "image_url": "/uploads/unique-filename.jpg",
  "created_at": "2023-10-09T12:00:00",
  "updated_at": "2023-10-09T12:00:00"
}
```

## Image Upload Features

- **Supported formats**: JPEG, PNG, GIF, BMP, WebP
- **Automatic optimization**: Images larger than 1200px width are automatically resized
- **Unique filenames**: Each uploaded image gets a unique UUID-based filename
- **File validation**: Only valid image files are accepted
- **Static serving**: Images are served directly via `/uploads/` endpoint

## Testing

Run the comprehensive test suite including image upload:
```bash
python test_images.py
```

Run basic CRUD tests:
```bash
python test_api.py
```
