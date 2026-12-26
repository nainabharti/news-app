import requests
import os
from dotenv import load_dotenv

#Load environment variables
load_dotenv()

#Get API key
api_key = os.getenv("NEWS_API_KEY")

#News API endpoint
url = "https://newsapi.org/v2/top-headlines"

#Request parameters
params = {
    "country": "in",
    "pageSize": 10,
    "apiKey": api_key
}

#Send GET request
response = requests.get(url, params=params)

#Display response
print("Status Code:", response.status_code)

data = response.json()

print(data)