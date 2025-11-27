# Article CRUD Flutter App

A Flutter application that provides a complete interface for the FastAPI Article CRUD API with image upload functionality.

## Features

- 📝 Create new articles with optional image upload
- 📋 View all articles with images
- 🔧 Upload images to existing articles
- 🗑️ Delete articles and images
- 📱 Modern, responsive UI design
- 🖼️ Image caching for better performance

## Screenshots

This Flutter app replicates all functionality from the original HTML demo with a native mobile interface.

## Requirements

- Flutter SDK (>=3.0.0)
- Dart SDK
- Running FastAPI server on `http://localhost:8000`

## Installation

1. Navigate to the flutter app directory:
   ```bash
   cd flutter_app
   ```

2. Install dependencies:
   ```bash
   flutter pub get
   ```

3. Make sure your FastAPI server is running on port 8000.

4. Run the app:
   ```bash
   flutter run
   ```

## Dependencies

- **http**: For API calls to the FastAPI backend
- **image_picker**: For selecting images from gallery/camera
- **cached_network_image**: For efficient image loading and caching
- **intl**: For date formatting

## API Integration

The app connects to the FastAPI server at `http://localhost:8000` and uses the following endpoints:

- `GET /articles/` - Fetch all articles
- `POST /articles/` - Create article without image
- `POST /articles/with-image/` - Create article with image
- `POST /articles/{id}/upload-image` - Upload image to existing article
- `DELETE /articles/{id}` - Delete article
- `DELETE /articles/{id}/image` - Delete article image

## Project Structure

```
lib/
├── main.dart                 # App entry point
├── models/
│   └── article.dart         # Article data model
├── services/
│   └── api_service.dart     # API communication
├── screens/
│   └── article_crud_screen.dart  # Main screen
└── widgets/
    ├── article_card.dart    # Article display widget
    ├── create_article_form.dart  # Article creation form
    └── upload_image_form.dart    # Image upload form
```

## Usage

1. **Create Article**: Fill in the title, content, and author fields. Optionally select an image and tap "Create Article".

2. **View Articles**: All articles are displayed in cards showing title, author, content, creation date, and image (if available).

3. **Upload Image**: Enter an article ID, select an image, and tap "Upload Image" to add an image to an existing article.

4. **Delete Article**: Tap the "Delete Article" button on any article card.

5. **Delete Image**: Tap the "Delete Image" button on articles that have images.

## Error Handling

The app includes comprehensive error handling for:
- Network connectivity issues
- API server errors
- Invalid form inputs
- Image upload failures

All errors are displayed as user-friendly snackbar messages.

## Development

To modify the API base URL, update the `baseUrl` constant in `lib/services/api_service.dart`.

For iOS deployment, you may need to update the `Info.plist` file to allow HTTP connections to localhost.
