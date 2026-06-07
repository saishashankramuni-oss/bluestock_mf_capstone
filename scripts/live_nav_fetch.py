import requests
import os

url = "https://www.amfiindia.com/spages/NAVAll.txt"

response = requests.get(url)

os.makedirs("data/raw", exist_ok=True)

with open("data/raw/nav_data.txt", "w", encoding="utf-8") as file:
    file.write(response.text)

print("NAV data downloaded successfully!")