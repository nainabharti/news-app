import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("NEWS_API_KEY")

# Check API key
if not api_key:
    print("API key not found. Please check your .env file.")
    exit()

# Display news categories
print("\n================================")
print("           INDIAN NEWS APP")
print("=================================")

print("\nChoose your news category:")
print("1. Technology")
print("2. Business")
print("3. Sports")
print("4. Health")
print("5. Entertainment")
print("6. General")

# Get user choice
choice = input("\nEnter your choice (1-6):")

# Identify selected category
if choice == "1":
    category = "technology"
elif choice == "2":
    category = "business"
elif choice == "3":
    category = "sports"
elif choice == "4":
    category = "health"
elif choice == "5":
    category = "entertainment"
elif choice == "6":
    category = "general"
else:
    print("Invalid choice! Please select between 1 and 6.")
    exit()

# News API endpoint
url = "https://newsapi.org/v2/everything"

# Request parameters

if category == "general":
    query = "India"
else:
    query = f"India AND {category}"
params = {
    "q": query,
    "language": "en",
    "sortBy": "publishedAt",
    "pageSize": 10,
    "apiKey": api_key
}

# Send GET request
try:
    response = requests.get(url, params=params, timeout=10)
except requests.exceptions.ConnectionError:
    print("Error: Please check your internet connection.")
    exit()
except requests.exceptions.Timeout:
    print("Error: The request timed out. Please try again.")
    exit()

# Display response status
print("\nStatus Code:", response.status_code)

# Convert response into Python dictionary
try:
    data = response.json()
except requests.exceptions.JSONDecodeError:
    print("Error: Unable to read the server response.")
    exit()

# Handle HTTP errors
if response.status_code != 200:
    print("\nSomething went wrong!")

    if response.status_code == 401:
        print("Invalid API key. Please check your .env file.")

    elif response.status_code == 429:
        print("API request limit exceeded. Try again later.")

    elif response.status_code == 400:
        print("Invalid request. Please check your search parameters.")

    else:
        print("Error:", response.status_code)
        print("Message:", data.get("message", "Unknown error"))
    exit()

# Extract articles
articles = data.get("articles", [])

# Display API information
print("API Status:", data.get("status"))
print("Total Results:", data.get("totalResults"))
print("Articles Received:", len(articles))

# Display news heading
print("\n====================================")
print("          LATEST {category.upper()} NEWS - INDIA")
print("====================================")

# Iterate through articles
for index, article in enumerate(articles, start=1):

    # Extract article information
    title = article.get("title") or "Title not available"
    description = article.get("description") or "Description not available"
    news_url = article.get("url") or "URL not available"

    # Extract source name
    source = article.get("source", {})
    source_name = source.get("name") or "Source not available"

    # Display article
    print(f"\nNEWS {index}")
    print("------------------------------------")
    print(f"Title: {title}")
    print(f"Source: {source_name}")
    print(f"Description: {description}")
    print(f"URL: {news_url}")
    print("------------------------------------")