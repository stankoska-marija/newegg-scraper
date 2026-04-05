import csv
import random
import time

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

BASE_URL = "https://www.newegg.com/Gaming-Desktop-PC/SubCategory/ID-3742/Page-{page}?PageSize=96"
OUTPUT_FILE = "PRODUCT_DATA.csv"
CSV_HEADERS = [
    "Product title",
    "Product description",
    "Product final pricing",
    "Product rating",
    "Product seller name",
    "Product image URL",
]
MAX_PRODUCTS = 1000
TOTAL_PAGES = 20


def safe_find_text(driver, by, value, default="N/A"):
    try:
        return driver.find_element(by, value).text
    except NoSuchElementException:
        return default


def safe_find_attribute(driver, by, value, tag, attribute, default="N/A"):
    try:
        element = driver.find_element(by, value)
        return element.find_element(By.TAG_NAME, tag).get_attribute(attribute)
    except NoSuchElementException:
        return default


def get_rating(driver):
    try:
        rating_element = driver.find_element(By.CLASS_NAME, "product-rating")
        title = rating_element.find_element(By.TAG_NAME, "i").get_attribute("title")
        return title.split(" eggs")[0]
    except NoSuchElementException:
        return "N/A"


def get_seller(driver):
    try:
        seller_elements = driver.find_elements(
            By.XPATH, '//div[@class="product-seller no-border-bottom"]'
        )
        for element in seller_elements:
            lines = element.text.split("\n")
            if lines:
                return lines[0]
        return "Newegg"
    except NoSuchElementException:
        return "Newegg"


def scrape_product_details(driver):
    return {
        "title": safe_find_text(driver, By.XPATH, '//h1[@class="product-title"]'),
        "description": safe_find_text(driver, By.XPATH, '//div[@class="product-bullets"]'),
        "price": safe_find_text(driver, By.XPATH, '//li[@class="price-current"]'),
        "rating": get_rating(driver),
        "seller": get_seller(driver),
    }


def scrape_page(driver, url, writer):
    driver.get(url)
    time.sleep(random.randint(1, 3))

    product_links = driver.find_elements(By.CLASS_NAME, "item-img")
    scraped = 0

    for link in product_links:
        time.sleep(random.randint(3, 9))

        img_url = link.find_element(By.TAG_NAME, "img").get_attribute("src")
        product_href = link.get_attribute("href")

        driver.execute_script("window.open(arguments[0]);", product_href)
        driver.switch_to.window(driver.window_handles[1])
        time.sleep(random.randint(8, 16))

        product = scrape_product_details(driver)

        driver.close()
        driver.switch_to.window(driver.window_handles[0])

        if product["title"] == "N/A":
            continue

        writer.writerow([
            product["title"],
            product["description"],
            product["price"],
            product["rating"],
            product["seller"],
            img_url,
        ])
        scraped += 1
        print(f"Scraped: {scraped}")

    return scraped


def main():
    total_scraped = 0

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(CSV_HEADERS)

        for page in range(1, TOTAL_PAGES + 1):
            if total_scraped >= 1:
                break
            print(total_scraped)

            url = BASE_URL.format(page=page)
            driver = webdriver.Chrome()

            try:
                total_scraped += scrape_page(driver, url, writer)
            finally:
                driver.quit()

    print(f"Done. Total products scraped: {total_scraped}")


if __name__ == "__main__":
    main()