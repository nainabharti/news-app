📰 Python News App

A command-line News Application built using Python and NewsAPI. It allows users to search for India-related news based on categories and keywords, browse articles through pagination, and open selected articles directly in their default web browser.

✨ Features

- Category Selection: Choose from Technology, Business, Sports, Health, Entertainment, and General.
- Keyword Search: Search for news using custom keywords.
- India-related News: Search queries include India along with the selected category and keyword.
- Interactive Pagination: Navigate between news pages using Next and Previous options.
- Pagination Validation: Prevent navigation beyond the first and last available pages.
- Article Details: Display title, source, author, publication date, description, and URL.
- IST Date Conversion: Convert publication timestamps into Indian Standard Time.
- Open Articles in Browser: Open a selected news article directly in your default browser.
- Input Validation: Handle invalid category selections, empty keywords, invalid page numbers, and invalid article selections.
- Error Handling: Handle connection errors, timeouts, invalid API keys, request limits, and unsuccessful API responses.

🛠️ Technologies Used

- Python
- Requests
- NewsAPI
- python-dotenv
- JSON (API response format)
- datetime and timezone
- math
- webbrowser

📂 Project Structure

news-app/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/nainabharti/news-app.git

2. Navigate to the Project Directory

cd news-app

3. Create a Virtual Environment

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

4. Install Dependencies

pip install -r requirements.txt

5. Get Your NewsAPI Key

- Visit "NewsAPI" (https://newsapi.org/).
- Create an account.
- Generate your API key.

6. Configure Environment Variables

Create a ".env" file in the root directory:

NEWS_API_KEY=your_actual_api_key

Important: Never upload your API key or ".env" file to GitHub.

7. Run the Application

python main.py

🚀 How to Use

1. Run the application.
2. Select a news category.
3. Enter a keyword to search.
4. Enter the starting page number.
5. Browse the displayed news articles.
6. Enter an article number to open it in your browser, or enter "0" to skip.
7. Use the navigation menu to move to the next or previous page.
8. Select Exit to close the application.

📸 Application Preview

The application displays:

- News headlines and descriptions.
- News source and author.
- Publication date and time in IST.
- Article URLs.
- Pagination and article-opening menus.

Add your terminal screenshots here to demonstrate the application's output.

📚 Concepts Practiced

Through this project, I practiced:

- Python functions and conditional statements.
- Loops and user input handling.
- Exception handling using "try-except".
- Working with external APIs.
- HTTP requests and JSON responses.
- Environment variables and API key security.
- Date and timezone conversion.
- Pagination and list indexing.
- Opening URLs using Python's standard library.
- Git and GitHub version control.

🔮 Future Scope

Possible improvements for future versions:

- Save favourite news articles.
- Add a graphical user interface.
- Refactor the application into separate modules.
- Add automated tests.
- Support additional search filters.

👩‍💻 Author

Naina Bharti

- GitHub: "@nainabharti" (https://github.com/nainabharti)

---

Built with Python as a hands-on project to practice API integration, automation, and error handling.