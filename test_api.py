import requests
import json

# Base URL for the API
BASE_URL = "http://localhost:8000"


def test_crud_operations():
    """Test all CRUD operations"""

    print("🚀 Testing FastAPI Article CRUD Operations\n")

    # Test 1: Create an article
    print("1. Creating a new article...")
    article_data = {
        "title": "Introduction to FastAPI",
        "content": "FastAPI is a modern, fast (high-performance), web framework for building APIs with Python 3.7+ based on standard Python type hints.",
        "author": "Tech Writer"
    }

    response = requests.post(f"{BASE_URL}/articles/", json=article_data)
    if response.status_code == 201:
        created_article = response.json()
        article_id = created_article["id"]
        print(f"✅ Article created successfully with ID: {article_id}")
        print(f"   Title: {created_article['title']}")
        print(f"   Author: {created_article['author']}\n")
    else:
        print(f"❌ Failed to create article: {response.status_code}\n")
        return

    # Test 2: Get all articles
    print("2. Fetching all articles...")
    response = requests.get(f"{BASE_URL}/articles/")
    if response.status_code == 200:
        articles = response.json()
        print(f"✅ Found {len(articles)} article(s)")
        for article in articles:
            print(f"   - ID: {article['id']}, Title: {article['title']}")
        print()
    else:
        print(f"❌ Failed to fetch articles: {response.status_code}\n")

    # Test 3: Get specific article
    print(f"3. Fetching article with ID {article_id}...")
    response = requests.get(f"{BASE_URL}/articles/{article_id}")
    if response.status_code == 200:
        article = response.json()
        print(f"✅ Article found:")
        print(f"   Title: {article['title']}")
        print(f"   Content: {article['content'][:50]}...")
        print(f"   Author: {article['author']}")
        print(f"   Created: {article['created_at']}\n")
    else:
        print(f"❌ Failed to fetch article: {response.status_code}\n")

    # Test 4: Update the article
    print(f"4. Updating article with ID {article_id}...")
    update_data = {
        "title": "Advanced FastAPI Tutorial",
        "content": "This is an updated comprehensive guide to FastAPI with advanced features and best practices."
    }

    response = requests.put(
        f"{BASE_URL}/articles/{article_id}", json=update_data)
    if response.status_code == 200:
        updated_article = response.json()
        print(f"✅ Article updated successfully:")
        print(f"   New Title: {updated_article['title']}")
        print(f"   Updated: {updated_article['updated_at']}\n")
    else:
        print(f"❌ Failed to update article: {response.status_code}\n")

    # Test 5: Create another article
    print("5. Creating another article...")
    article_data2 = {
        "title": "Python Best Practices",
        "content": "A comprehensive guide to Python programming best practices and coding standards.",
        "author": "Python Expert"
    }

    response = requests.post(f"{BASE_URL}/articles/", json=article_data2)
    if response.status_code == 201:
        article2 = response.json()
        article2_id = article2["id"]
        print(f"✅ Second article created with ID: {article2_id}\n")
    else:
        print(f"❌ Failed to create second article: {response.status_code}\n")

    # Test 6: Get all articles again
    print("6. Fetching all articles again...")
    response = requests.get(f"{BASE_URL}/articles/")
    if response.status_code == 200:
        articles = response.json()
        print(f"✅ Now we have {len(articles)} article(s):")
        for article in articles:
            print(
                f"   - ID: {article['id']}, Title: {article['title']}, Author: {article['author']}")
        print()
    else:
        print(f"❌ Failed to fetch articles: {response.status_code}\n")

    # Test 7: Delete an article
    print(f"7. Deleting article with ID {article2_id}...")
    response = requests.delete(f"{BASE_URL}/articles/{article2_id}")
    if response.status_code == 200:
        deleted_article = response.json()
        print(f"✅ Article '{deleted_article['title']}' deleted successfully\n")
    else:
        print(f"❌ Failed to delete article: {response.status_code}\n")

    # Test 8: Verify deletion
    print("8. Verifying deletion - fetching all articles...")
    response = requests.get(f"{BASE_URL}/articles/")
    if response.status_code == 200:
        articles = response.json()
        print(f"✅ Now we have {len(articles)} article(s) remaining:")
        for article in articles:
            print(f"   - ID: {article['id']}, Title: {article['title']}")
        print()
    else:
        print(f"❌ Failed to fetch articles: {response.status_code}\n")

    print("🎉 CRUD operations test completed!")


if __name__ == "__main__":
    try:
        test_crud_operations()
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the API. Make sure the FastAPI server is running on http://localhost:8000")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
