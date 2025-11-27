#!/bin/bash

# Flutter App Setup Script
echo "🚀 Setting up Flutter Article CRUD App..."

# Check if Flutter is installed
if ! command -v flutter &> /dev/null; then
    echo "❌ Flutter is not installed. Please install Flutter first."
    echo "Visit: https://docs.flutter.dev/get-started/install"
    exit 1
fi

# Navigate to flutter app directory
cd flutter_app

echo "📦 Installing Flutter dependencies..."
flutter pub get

echo "🔧 Running Flutter doctor to check setup..."
flutter doctor

echo "✅ Flutter app setup complete!"
echo ""
echo "To run the app:"
echo "1. Make sure your FastAPI server is running on http://localhost:8000"
echo "2. cd flutter_app"
echo "3. flutter run"
echo ""
echo "For iOS simulator: flutter run"
echo "For Android emulator: flutter run"
echo "For web: flutter run -d chrome"
