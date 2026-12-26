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

# News API endpoint
url = "https://newsapi.org/v2/everything"

# Request parameters
params = {
    "q": "India",
    "language": "en",
    "sortBy": "publishedAt",
    "pageSize": 10,
    "apiKey": api_key
}

# Send GET request
response = requests.get(url, params=params)

# Display response status
print("Status Code:", response.status_code)

# Convert response into Python dictionary
data = response.json()

# Extract articles
articles = data.get("articles", [])
print("API Status:", data.get("status"))
print("Total Results:", data.get("totalResults"))
print("Articles Received:", len(articles))

# Display news heading
print("\n====================================")
print("          LATEST NEWS - INDIA")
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