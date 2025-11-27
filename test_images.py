import requests
import json
import os
from PIL import Image
import io

# Base URL for the API
BASE_URL = "http://localhost:8001"

def create_sample_image(filename: str, size: tuple = (300, 200), color: str = "blue"):
    """Create a sample image for testing"""
    img = Image.new('RGB', size, color=color)
    img.save(filename)
    return filename

def test_crud_with_images():
    """Test all CRUD operations including image upload"""
    
    print("🚀 Testing FastAPI Article CRUD Operations with Image Upload\n")
    
    # Create sample images for testing
    sample_image1 = create_sample_image("test_image1.jpg", (400, 300), "lightblue")
    sample_image2 = create_sample_image("test_image2.png", (500, 400), "lightgreen")
    
    try:
        # Test 1: Create an article without image
        print("1. Creating a new article without image...")
        article_data = {
            "title": "Introduction to FastAPI",
            "content": "FastAPI is a modern, fast web framework for building APIs with Python.",
            "author": "Tech Writer"
        }
        
        response = requests.post(f"{BASE_URL}/articles/", json=article_data)
        if response.status_code == 201:
            article1 = response.json()
            article1_id = article1["id"]
            print(f"✅ Article created successfully with ID: {article1_id}")
            print(f"   Title: {article1['title']}")
            print(f"   Image URL: {article1.get('image_url', 'None')}\n")
        else:
            print(f"❌ Failed to create article: {response.status_code}\n")
            return
        
        # Test 2: Create an article with image
        print("2. Creating a new article with image...")
        with open(sample_image1, 'rb') as img_file:
            files = {'image': ('test_image1.jpg', img_file, 'image/jpeg')}
            data = {
                'title': 'Python Best Practices with Image',
                'content': 'A comprehensive guide to Python programming with visual examples.',
                'author': 'Python Expert'
            }
            
            response = requests.post(f"{BASE_URL}/articles/with-image/", files=files, data=data)
            
        if response.status_code == 201:
            article2 = response.json()
            article2_id = article2["id"]
            print(f"✅ Article with image created successfully with ID: {article2_id}")
            print(f"   Title: {article2['title']}")
            print(f"   Image URL: {article2.get('image_url', 'None')}\n")
        else:
            print(f"❌ Failed to create article with image: {response.status_code}")
            print(f"Response: {response.text}\n")
        
        # Test 3: Upload image to existing article
        print(f"3. Uploading image to existing article (ID: {article1_id})...")
        with open(sample_image2, 'rb') as img_file:
            files = {'image': ('test_image2.png', img_file, 'image/png')}
            response = requests.post(f"{BASE_URL}/articles/{article1_id}/upload-image", files=files)
            
        if response.status_code == 200:
            updated_article = response.json()
            print(f"✅ Image uploaded successfully to article {article1_id}")
            print(f"   New Image URL: {updated_article.get('image_url', 'None')}\n")
        else:
            print(f"❌ Failed to upload image: {response.status_code}")
            print(f"Response: {response.text}\n")
        
        # Test 4: Get all articles and check images
        print("4. Fetching all articles to check images...")
        response = requests.get(f"{BASE_URL}/articles/")
        if response.status_code == 200:
            articles = response.json()
            print(f"✅ Found {len(articles)} article(s):")
            for article in articles:
                image_status = "✅ Has image" if article.get('image_url') else "❌ No image"
                print(f"   - ID: {article['id']}, Title: {article['title'][:30]}..., {image_status}")
            print()
        else:
            print(f"❌ Failed to fetch articles: {response.status_code}\n")
        
        # Test 5: Test image access
        print("5. Testing image access...")
        if article2.get('image_url'):
            image_url = f"{BASE_URL}{article2['image_url']}"
            response = requests.get(image_url)
            if response.status_code == 200:
                print(f"✅ Image accessible at: {image_url}")
                print(f"   Content type: {response.headers.get('content-type', 'unknown')}")
                print(f"   Content length: {response.headers.get('content-length', 'unknown')} bytes\n")
            else:
                print(f"❌ Failed to access image: {response.status_code}\n")
        
        # Test 6: Delete image from article
        if hasattr(locals(), 'article2_id') and article2.get('image_url'):
            print(f"6. Deleting image from article {article2_id}...")
            response = requests.delete(f"{BASE_URL}/articles/{article2_id}/image")
            if response.status_code == 200:
                print(f"✅ Image deleted successfully from article {article2_id}\n")
            else:
                print(f"❌ Failed to delete image: {response.status_code}\n")
        
        # Test 7: Update article with new image
        if hasattr(locals(), 'article1_id'):
            print(f"7. Updating article {article1_id} with new image...")
            update_data = {
                "title": "Updated Article with New Image",
                "content": "This article has been updated with new content and image."
            }
            
            # First update the article content
            response = requests.put(f"{BASE_URL}/articles/{article1_id}", json=update_data)
            if response.status_code == 200:
                print(f"✅ Article content updated successfully")
                
                # Then update the image
                with open(sample_image1, 'rb') as img_file:
                    files = {'image': ('new_test_image.jpg', img_file, 'image/jpeg')}
                    response = requests.post(f"{BASE_URL}/articles/{article1_id}/upload-image", files=files)
                    
                if response.status_code == 200:
                    updated_article = response.json()
                    print(f"✅ Article image updated successfully")
                    print(f"   Updated title: {updated_article['title']}")
                    print(f"   Image URL: {updated_article.get('image_url', 'None')}\n")
                else:
                    print(f"❌ Failed to update image: {response.status_code}\n")
            else:
                print(f"❌ Failed to update article: {response.status_code}\n")
        
        # Test 8: Final verification
        print("8. Final verification - fetching all articles...")
        response = requests.get(f"{BASE_URL}/articles/")
        if response.status_code == 200:
            articles = response.json()
            print(f"✅ Final state - {len(articles)} article(s):")
            for article in articles:
                image_status = "✅ Has image" if article.get('image_url') else "❌ No image"
                print(f"   - ID: {article['id']}")
                print(f"     Title: {article['title']}")
                print(f"     Author: {article['author']}")
                print(f"     Image: {image_status}")
                if article.get('image_url'):
                    print(f"     Image URL: {article['image_url']}")
                print()
        
        print("🎉 CRUD operations with image upload test completed!")
        
    finally:
        # Clean up test images
        for img_file in [sample_image1, sample_image2]:
            if os.path.exists(img_file):
                os.remove(img_file)
                print(f"🧹 Cleaned up test file: {img_file}")

if __name__ == "__main__":
    try:
        test_crud_with_images()
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the API. Make sure the FastAPI server is running on http://localhost:8000")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
