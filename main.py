import requests
import os
from dotenv import load_dotenv
from datetime import datetime, timezone, timedelta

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

# Get keyword from the user
keyword = input("\nEnter a keyword to search: ").strip()

# Validate keyword
if not keyword:
    print("Error: Keyword cannot be empty!")
    exit()

# Request parameters
if category == "general":
    query = f'India AND "{keyword}"'
else:
    query = f'India AND {category} AND "{keyword}"'

# Page number input and validation
try:
    page_number = int(input("\nEnter page number: "))
except ValueError:
    print("Error: Please enter a valid number.")
    exit()

if page_number <= 0:
    print("Error: Page number must be greater than 0.")
    exit()

# News API endpoint
url = "https://newsapi.org/v2/everything"

# IST timezone
ist = timezone(timedelta(hours=5, minutes=30))

# Interactive pagination loop
while True:

    print(f"\nFetching Page {page_number}...")

    params = {
        "q": query,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 10,
        "page": page_number,
        "apiKey": api_key
    }

# Send GET request
    try:
        response = requests.get(url, params=params, timeout=10)
    except requests.exceptions.ConnectionError:
        print("Error: Please check your internet connection.")
        break
    except requests.exceptions.Timeout:
        print("Error: The request timed out. Please try again.")
        break

    # Display response status
    print("\nStatus Code:", response.status_code)

    # Convert response into Python dictionary
    try:
        data = response.json()
    except requests.exceptions.JSONDecodeError:
        print("Error: Unable to read the server response.")
        break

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
        break

    # Extract articles
    articles = data.get("articles", [])

    # Display API information
    print("API Status:", data.get("status"))
    print("Total Results:", data.get("totalResults"))
    print("Articles Received:", len(articles))

    # Check whether articles are available
    if not articles:
        print("\nNo news articles found for this category.")
        break

    # Display news heading
    print("\n====================================")
    print("          LATEST {category.upper()} NEWS - INDIA")
    print("====================================")

    # Iterate through articles
    for index, article in enumerate(articles, start=1):

        # Extract article information
        title = article.get("title") or "Title not available"
        description = article.get("description") or "Description not available"
        author = article.get("author") or "Author name not available"
        published_at = article.get("publishedAt") or "Publication date not mention"
        news_url = article.get("url") or "URL not available"

        #Format publication date
        if published_at != "Date not available":
            date_object = datetime.strptime(published_at, "%Y-%m-%dT%H:%M:%SZ")
            ist = timezone(timedelta(hours=5, minutes=30))
            date_object = date_object.replace(tzinfo=timezone.utc)
            date_object = date_object.astimezone(ist)
            formatted_date = date_object.strftime("%d %B %Y, %I:%M %p IST")
        else:
            formatted_date = published_at

        # Extract source name
        source = article.get("source", {})
        source_name = source.get("name") or "Source not available"

        # Display article
        print(f"\nNEWS {index}")
        print("------------------------------------")
        print(f"Title: {title}")
        print(f"Source: {source_name}")
        print(f"Description: {description}")
        print(f"Author: {author}")
        print(f"Published At: {formatted_date}")
        print(f"URL: {news_url}")
        print("------------------------------------")

    # Navigation menu
    print("\n========== PAGE NAVIGATION ==========")
    print(f"Current Page: {page_number}")
    print("1. Next Page")
    print("2. Previous Page")
    print("3. Exit")

    navigation_choice = input("\nEnter your choice: ").strip()

    if navigation_choice == "1":
        page_number += 1

    elif navigation_choice == "2":
        if page_number > 1:
            page_number -= 1
        else:
            print("You are already on the first page.")

    elif navigation_choice == "3":
        print("Thnak you for using News App!")
        break

    else:
        print("Invalid choice. Please try again.")