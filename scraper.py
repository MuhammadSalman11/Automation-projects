# import requests
# from bs4 import BeautifulSoup
# import json

# base_url = "http://books.toscrape.com/catalogue/page-{}.html"

# headers = {
#     "User-Agent": "Mozilla/5.0"
# }

# all_books = []

# # 🔁 Loop through 50 pages
# for page in range(1, 51):

#     url = base_url.format(page)
#     print(f"Scraping page {page}...")

#     response = requests.get(url, headers=headers)
#     soup = BeautifulSoup(response.text, "html.parser")

#     books = soup.find_all("article", class_="product_pod")

#     for book in books:
#         title = book.h3.a["title"]
#         price = book.find("p", class_="price_color").text

#         all_books.append({
#             "title": title,
#             "price": price
#         })

# # 💾 Save to JSON file
# with open("all_books.json", "w", encoding="utf-8") as file:
#     json.dump(all_books, file, indent=4, ensure_ascii=False)

# print("Scraping completed! Data saved in all_books.json")

# print(f"Total books scraped: {len(all_books)}")



import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

base_url = "http://books.toscrape.com/catalogue/page-{}.html"

headers = {
    "User-Agent": "Mozilla/5.0"
}

all_books = []

for page in range(1, 51):
    print(f"Scraping page {page}...")

    url = base_url.format(page)
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text

        all_books.append({
            "Title": title,
            "Price": price
        })

    time.sleep(1)  # important to avoid blocking

# 📊 Convert to DataFrame
df = pd.DataFrame(all_books)

# 💾 Save to Excel file
# df.to_excel("books.xlsx", index=False)
df.to_csv("books.csv", index=False)

print("Data saved successfully in books.xlsx")