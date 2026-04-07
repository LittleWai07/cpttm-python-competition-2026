import requests
from bs4 import BeautifulSoup
import datetime

date = datetime.datetime.strptime(input("Enter the date to search ('Year Month Day'): "), "%Y %m %d")
keywords = input("Enter some keywords (Use space to seperate each keyword): ").split()

response = requests.get(f"https://www.macaodaily.com/html/{date.year}-{str(date.month).zfill(2)}/{str(date.day).zfill(2)}/node_1.htm")

response.encoding = "utf-8"

# print(response.text)

soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", attrs = {
    "id": "table15"
})

a_tags = table.find_all("a")

pages = []

for a_tag in a_tags:
    if a_tag.attrs.get("href") and 'content' in a_tag.attrs.get("href"):
        pages.append(
            [
                a_tag.text,
                f"https://www.macaodaily.com/html/{date.year}-{str(date.month).zfill(2)}/{str(date.day).zfill(2)}/{a_tag.attrs.get("href")}"
            ]
        )

for page in pages[:10]:
    page_response = requests.get(page[1])

    page_response.encoding = "utf-8"

    page_soup = BeautifulSoup(page_response.text, "html.parser")

    for keyword in keywords:
        if keyword in '\n'.join([tag.text for tag in page_soup.find_all("p") if tag.text.strip()]):
            break
    else:
        continue

    print("Title:", page[0], "Keyword:", keyword)

    for tag in page_soup.find_all("p"):
        if not tag.text.strip(): continue
        print(tag.text)