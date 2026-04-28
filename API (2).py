import requests
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from sqlalchemy import create_engine

def run_pipeline():
    driver = webdriver.Chrome()
    driver.get("https://books.toscrape.com/")

    data = []
    books = driver.find_elements(By.CLASS_NAME, "product_pod")[:10]

    for b in books:
        title = b.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        price = b.find_element(By.CLASS_NAME, "price_color").text
        data.append([title, price])

    driver.quit()

    df1 = pd.DataFrame(data, columns=["title", "price"])

    try:
        res = requests.get("https://dummyjson.com/products").json()["products"]
        df2 = pd.DataFrame(res)[["title", "price"]]
    except:
        df2 = pd.DataFrame(columns=["title", "price"])

    df1["price"] = df1["price"].str.replace("£", "").astype(float)
    df2["price"] = df2["price"].astype(float)

    final = pd.concat([df1, df2], ignore_index=True)
    final["title"] = final["title"].str.strip()
    final = final.drop_duplicates(subset=["title"])
    final["price"] = final["price"].fillna(0)

    final.to_csv("products_clean.csv", index=False)

    engine = create_engine("sqlite:///products.db")
    final.to_sql("products", engine, if_exists="replace", index=False)

    print(len(final))
    print(final.head())

if __name__ == "__main__":
    run_pipeline()