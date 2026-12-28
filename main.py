import requests
import os
import math
import webbrowser

from dotenv import load_dotenv
from datetime import datetime, timezone, timedelta


# Load API key
load_dotenv()

api_key = os.getenv("NEWS_API_KEY")

if not api_key:
    print("API key not found. Please check your .env file.")
    exit()


# News categories
print("\n========== NEWS APP ==========")
print("1. Technology")
print("2. Business")
print("3. Sports")
print("4. Health")
print("5. Entertainment")
print("6. General")

choice = input("\nChoose a news category (1-6): ")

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
    print("Invalid choice. Please select between 1 and 6.")
    exit()


# Keyword input
keyword = input("\nEnter a keyword to search: ").strip()

if not keyword:
    print("Error: Keyword cannot be empty!")
    exit()


# Create search query
if category == "general":
    query = f'India AND "{keyword}"'
else:
    query = f'India AND {category} AND "{keyword}"'


# Initial page number input
try:
    page_number = int(input("\nEnter starting page number: "))
except ValueError:
    print("Error: Please enter a valid number.")
    exit()

if page_number <= 0:
    print("Error: Page number must be greater than 0.")
    exit()


# API URL
url = "https://newsapi.org/v2/everything"

# Page size
page_size = 10

# IST timezone
ist = timezone(timedelta(hours=5, minutes=30))


# Interactive pagination loop
while True:

    print(f"\nFetching Page {page_number}...")

    # API request parameters
    params = {
        "q": query,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": page_size,
        "page": page_number,
        "apiKey": api_key
    }

    # Send API request
    try:
        response = requests.get(url, params=params, timeout=10)

    except requests.exceptions.ConnectionError:
        print("Error: Please check your internet connection.")
        break

    except requests.exceptions.Timeout:
        print("Error: The request timed out. Please try again.")
        break

    # Check response status
    print("\nStatus Code:", response.status_code)

    try:
        data = response.json()

    except requests.exceptions.JSONDecodeError:
        print("Error: Unable to read the server response.")
        break

    # Handle API errors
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

    # Extract articles and total results
    articles = data.get("articles", [])
    total_results = data.get("totalResults", 0)

    # Calculate total pages
    total_pages = math.ceil(total_results / page_size)

    print("API Status:", data.get("status"))
    print("Total Results:", total_results)
    print("Total Pages:", total_pages)
    print("Articles Received:", len(articles))

    # Check for empty articles
    if not articles:
        print("\nNo news articles found for this page.")
        break

    # Display news articles
    for index, article in enumerate(articles, start=1):

        title = article.get("title") or "Title not available"
        description = article.get("description") or "Description not available"
        news_url = article.get("url") or "URL not available"
        author = article.get("author") or "Author not available"
        published_at = article.get("publishedAt") or "Date not available"

        # Convert publication date into IST
        if published_at != "Date not available":

            date_object = datetime.fromisoformat(
                published_at.replace("Z", "+00:00")
            )

            date_object = date_object.astimezone(ist)

            formatted_date = date_object.strftime(
                "%d %B %Y, %I:%M %p IST"
            )

        else:
            formatted_date = published_at

        # Extract source name
        source = article.get("source", {})
        source_name = source.get("name") or "Source not available"

        print(f"\nNEWS {index}")
        print("--------------------------------------------")
        print(f"Title: {title}")
        print(f"Source: {source_name}")
        print(f"Author: {author}")
        print(f"Published At: {formatted_date}")
        print(f"Description: {description}")
        print(f"URL: {news_url}")
        print("--------------------------------------------")

    # Open article feature
    print("\n========== OPEN ARTICLE ==========")

    try:
        article_number = int(
            input("Enter article number to open (0 to skip): ")
        )

    except ValueError:
        print("Please enter a valid number.")
        article_number = -1

    if article_number == 0:
        print("Skipping article opening.")

    elif article_number < 0:
        if article_number != -1:
            print("Article number must be positive.")

    elif article_number > len(articles):
        print("Invalid article number.")

    else:
        selected_article = articles[article_number - 1]

        selected_url = selected_article.get("url")

        if selected_url:
            print(f"Opening article {article_number} in your browser...")
            webbrowser.open(selected_url)

        else:
            print("Article URL is not available.")

    # Navigation menu
    print("\n========== PAGE NAVIGATION ==========")
    print(f"Current Page: {page_number} of {total_pages}")
    print("1. Next Page")
    print("2. Previous Page")
    print("3. Exit")

    navigation_choice = input("\nEnter your choice: ").strip()

    # Next page
    if navigation_choice == "1":

        if page_number < total_pages:
            page_number += 1
        else:
            print("You are already on the last page.")

    # Previous page
    elif navigation_choice == "2":

        if page_number > 1:
            page_number -= 1
        else:
            print("You are already on the first page.")

    # Exit
    elif navigation_choice == "3":
        print("Thank you for using News App!")
        break

    # Invalid choice
    else:
        print("Invalid choice. Please try again.")