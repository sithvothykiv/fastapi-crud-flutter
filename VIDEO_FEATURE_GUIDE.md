# 🎬 Video Upload Feature - Implementation Guide

## Overview
I've successfully added video upload functionality to both the Python FastAPI backend and Flutter mobile app!

## 🔧 Backend Changes (Python FastAPI)

### 1. Database Schema Update
Added `video_url` column to the Article model:
```python
video_url = Column(String(500), nullable=True)
```

### 2. New API Endpoints

#### Upload Video to Existing Article
```
POST /articles/{article_id}/upload-video
```
- Accepts video file (mp4, mov, avi, mkv, webm, flv, wmv)
- Returns updated article with video URL

#### Delete Video from Article
```
DELETE /articles/{article_id}/video
```
- Removes video file and clears video_url from database

#### Create Article with Both Image and Video
```
POST /articles/with-media/
```
- Accepts title, content, author, optional image, and optional video
- Creates article with both media types

### 3. Video Validation
Added video file validation function:
```python
def validate_video_file(file: UploadFile) -> bool
```
Supports formats: .mp4, .mov, .avi, .mkv, .webm, .flv, .wmv

### 4. Migration Script
Run `migrate_add_video.py` to add video_url column to existing database:
```bash
python3 migrate_add_video.py
```

## 📱 Flutter App Changes

### 1. Updated Models
Added `videoUrl` field to Article model:
```dart
final String? videoUrl;
```

### 2. New API Methods
- `uploadVideoToArticle(int articleId, File videoFile)`
- `deleteArticleVideo(int articleId)`
- `createArticleWithMedia(CreateArticle, File? image, File? video)`

### 3. New Widgets

#### UploadVideoForm Widget
- Video file picker using `file_picker` package
- Upload video to existing articles
- Shows selected video filename

#### Updated ArticleCard Widget
- Displays video indicator when video is attached
- Shows video filename
- Delete Video button (purple)
- Improved layout with Wrap for buttons

### 4. Updated Dependencies
Added to `pubspec.yaml`:
```yaml
file_picker: ^6.1.1
video_player: ^2.8.1
```

## 🚀 Usage

### Backend
1. Run migration:
   ```bash
   cd /Users/kivsithvothy/Downloads/fastapi-crud-flutter
   python3 migrate_add_video.py
   ```

2. Start FastAPI server:
   ```bash
   python3 main.py
   ```

### Flutter App
1. Install dependencies:
   ```bash
   cd flutter_app
   flutter pub get
   ```

2. Run the app:
   ```bash
   flutter run
   ```

## 🎯 Features

### In the Flutter App:
1. **Upload Video to Existing Article**
   - Navigate to "Upload Video to Existing Article" section
   - Enter article ID
   - Click "Select Video" button
   - Choose video file from device
   - Click "Upload Video"

2. **View Articles with Videos**
   - Articles with videos show a purple indicator
   - Displays video filename
   - Video icon for visual identification

3. **Delete Videos**
   - Click "Delete Video" button (purple) on articles with videos
   - Confirms deletion with dialog
   - Removes video file from server

## 📝 API Examples

### Upload Video to Article
```bash
curl -X POST "http://localhost:8000/articles/1/upload-video" \
  -F "video=@video.mp4"
```

### Delete Video
```bash
curl -X DELETE "http://localhost:8000/articles/1/video"
```

### Create Article with Media
```bash
curl -X POST "http://localhost:8000/articles/with-media/" \
  -F "title=My Article" \
  -F "content=Article content" \
  -F "author=John Doe" \
  -F "image=@photo.jpg" \
  -F "video=@video.mp4"
```

## 🔍 File Structure

### Backend Files Modified/Added:
- `main.py` - Added video endpoints and validation
- `database.py` - Added video_url column
- `schemas.py` - Added video_url to Article schema
- `crud.py` - Added update_article_video function
- `migrate_add_video.py` - New migration script

### Flutter Files Modified/Added:
- `lib/models/article.dart` - Added videoUrl field
- `lib/services/api_service.dart` - Added video API methods
- `lib/widgets/article_card.dart` - Added video display and delete
- `lib/widgets/upload_video_form.dart` - **NEW** video upload widget
- `lib/screens/article_crud_screen.dart` - Integrated video upload
- `pubspec.yaml` - Added file_picker and video_player

## ✨ Benefits

1. **Complete Media Support** - Handle both images and videos
2. **Flexible Upload** - Upload media during creation or later
3. **Individual Management** - Delete images and videos independently
4. **User-Friendly** - Clear visual indicators and file information
5. **Type Safety** - Proper validation for video file types
6. **Error Handling** - Comprehensive error messages

## 🎨 UI Enhancements

- **Purple Theme** for video-related features
- **Video Icons** for easy identification
- **Filename Display** to show which video is attached
- **Wrap Layout** for responsive button arrangement
- **Loading States** during upload operations

## 🔐 Permissions

Make sure to add appropriate permissions for video access:

### iOS (Info.plist)
```xml
<key>NSPhotoLibraryUsageDescription</key>
<string>This app needs access to photo library to select videos.</string>
```

### Android (AndroidManifest.xml)
```xml
<uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
```

## 🎉 Complete!

Your Article CRUD app now supports:
- ✅ Create articles with text
- ✅ Upload images
- ✅ Upload videos
- ✅ Delete images independently
- ✅ Delete videos independently
- ✅ View all media types
- ✅ Complete CRUD operations

Enjoy your enhanced multimedia article management system! 🚀
