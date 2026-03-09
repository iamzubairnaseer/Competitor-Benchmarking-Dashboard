# import requests
# import pandas as pd

# url = "https://bonanzasatrangi.com/collections/fragrances/products.json"

# data = requests.get(url).json()

# print(data['products'][0]["variants"][0].keys())

# products = []

# for p in data["products"]:
#     print(p['tags'])
# products.append({
#     "name": p["title"],
#     "price": p["variants"][0]["price"],
#     "vendor": p["vendor"],
#     "handle": p["handle"],
#     "size": p['tags'][0],
#     "gender": p['tags'][-1]
# })

# df = pd.DataFrame(products)

# df.to_csv("bs_raw.csv", index=False)

import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://bonanzasatrangi.com/collections/fragrances"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
html = response.text

soup = BeautifulSoup(html, "html.parser")

products = []

for product in soup.select(".sr4-product-info"):

    name = product.select_one(".sr4-product-title a")
    # price = product.select_one(".sr4-product-price .money")
    price_container = product.select_one(".sr4-product-price")
    discounted = price_container.select_one("ins .money")
    original = price_container.select_one("del .money")

    if discounted:
        discounted_price = discounted.get_text(strip=True)
        original_price = original.get_text(strip=True) if original else None
    else:
        discounted_price = 0
        original_price = price_container.select_one(
            ".money").get_text(strip=True)
    vendor = product.select_one(".sr4-product-vendor")

    if discounted:
        discount = float(discounted_price.replace("PKR", "").replace(",", "")) - \
            float(original_price.replace("PKR", "").replace(",", ""))
        dis_per = f"{int((1 - (float(discounted_price.replace("PKR", "").replace(",", ""))/float(original_price.replace("PKR", "").replace(",", ""))))*100)}%"
    else:
        discount = 0
        dis_per = "0%"

    data = {
        "product name": name.text.strip() if name else None,
        "discount %": dis_per,
        "original price (PKR)": original_price.replace("PKR", "").strip(),
        "discount (PKR)": str(discount).replace("PKR", "").strip(),
        "discounted price (PKR)": str(discounted_price).replace("PKR", "").strip(),
        "gender": vendor.text.strip() if vendor else None,
    }

    products.append(data)


df = pd.DataFrame(products)
df.to_csv(r".\..\data\bs_raw-discount-3.csv", index=False)
