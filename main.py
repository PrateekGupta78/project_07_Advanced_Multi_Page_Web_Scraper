import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://Books.toscrape.com/"

headers = {"User-Agent": "Mozilla/5.0"}

final_data = []

for page in range(2, 11):

    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    # print(url)

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.find_all("article", class_="product_pod")
    # print(len(products))

    for product in products:
        name = product.h3.a["title"]

        price = product.find("p", class_="price_color").text
        price = float(price.replace("Â£", ""))

        rating = product.p["class"][1]

        final_data.append([name, price, rating])
        
final_data = list(dict.fromkeys(tuple(row) for row in final_data))

df = pd.DataFrame(
    final_data,
    columns=["Product Name", "Price", "Rating"]
)


print(df.head)
    