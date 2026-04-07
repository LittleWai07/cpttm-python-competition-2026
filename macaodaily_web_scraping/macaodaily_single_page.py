import requests
from bs4 import BeautifulSoup

response = requests.get("https://www.macaodaily.com/html/2026-04/07/content_1899744.htm")

response.encoding = "utf-8"

# print(response.text)

soup = BeautifulSoup(response.text, "html.parser")

# print(soup.text)

# print(soup.find_all("p"))

for tag in soup.find_all("p"):
    if not tag.text.strip(): continue
    print(tag.text)