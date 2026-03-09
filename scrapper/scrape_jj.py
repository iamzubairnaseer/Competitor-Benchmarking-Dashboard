import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.junaidjamshed.com/fragrances.html"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
html = response.text

soup = BeautifulSoup(html, "html.parser")

products = []

for product in soup.select(".product-item-details"):

    # Product Name
    name = product.select_one(".product-item-name a").get_text(strip=True)

    # Price
    price = product.select_one(".price-wrapper .price").get_text(strip=True)
    price = price.replace("PKR", "").replace(
        ",", "").replace(".00", "").strip()

    data = {
        "product name": name if name else None,
        "discount %": "0",
        "original price (PKR)": price if price else None,
        "discount (PKR)": "0",
        "discounted price (PKR)": "0",
        # "gender": vendor.text.strip() if vendor else None,
    }

    products.append(data)

df = pd.DataFrame(products)
df.to_csv(r".\..\data\jj_raw.csv", index=False)
