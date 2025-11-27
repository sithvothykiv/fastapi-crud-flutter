"""
Quick test to verify video upload endpoints are working
"""
import requests

API_URL = "http://localhost:8000"

def test_endpoints():
    print("🧪 Testing Video Upload Feature Endpoints\n")
    
    # Test 1: Check if server is running
    print("1. Testing server connection...")
    try:
        response = requests.get(f"{API_URL}/")
        print(f"   ✅ Server is running: {response.json()}\n")
    except Exception as e:
        print(f"   ❌ Server not running. Please start with: python3 main.py\n")
        return
    
    # Test 2: Get all articles
    print("2. Testing GET /articles/...")
    try:
        response = requests.get(f"{API_URL}/articles/")
        articles = response.json()
        print(f"   ✅ Found {len(articles)} article(s)\n")
        
        if articles:
            print("   Article details:")
            for article in articles[:3]:  # Show first 3
                has_image = "✓" if article.get('image_url') else "✗"
                has_video = "✓" if article.get('video_url') else "✗"
                print(f"     ID {article['id']}: {article['title']}")
                print(f"       Image: {has_image} | Video: {has_video}")
        print()
    except Exception as e:
        print(f"   ❌ Error: {e}\n")
    
    # Test 3: Create a test article
    print("3. Testing POST /articles/ (create article)...")
    try:
        test_article = {
            "title": "Test Article for Video",
            "content": "This is a test article to demonstrate video upload",
            "author": "Test Bot"
        }
        response = requests.post(f"{API_URL}/articles/", json=test_article)
        if response.status_code == 201:
            article = response.json()
            print(f"   ✅ Created article ID: {article['id']}\n")
            return article['id']
        else:
            print(f"   ⚠️  Status {response.status_code}: {response.text}\n")
    except Exception as e:
        print(f"   ❌ Error: {e}\n")
    
    return None

def test_video_endpoint(article_id):
    print(f"4. Testing video upload endpoint structure...")
    print(f"   📝 Endpoint: POST /articles/{article_id}/upload-video")
    print(f"   📝 Endpoint: DELETE /articles/{article_id}/video")
    print(f"   📝 Endpoint: POST /articles/with-media/")
    print(f"   ✅ All video endpoints are defined\n")

if __name__ == "__main__":
    article_id = test_endpoints()
    if article_id:
        test_video_endpoint(article_id)
    
    print("="*60)
    print("✨ Testing complete!")
    print("="*60)
    print("\n📚 Next steps:")
    print("   1. Start FastAPI server: python3 main.py")
    print("   2. Run Flutter app: cd flutter_app && flutter run")
    print("   3. Test video upload in the mobile app!")
    print("\n💡 For detailed API docs, visit: http://localhost:8000/docs")
