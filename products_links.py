import os
import hashlib
from urllib.parse import urljoin

from parsel import Selector
from request import listing_page_request
from db import create_table, insert_data


BASE_URL = "https://www.bestwaywholesale.co.uk"
PAGE_SAVE_DIR = "pages"

category_url = "https://www.bestwaywholesale.co.uk/bread-cakes"


def get_hash(url):
    return hashlib.md5(url.encode("utf-8")).hexdigest()


def page_save(url, html):
    os.makedirs(PAGE_SAVE_DIR, exist_ok=True)

    page_hash = get_hash(url)
    file_path = os.path.join(PAGE_SAVE_DIR, f"{page_hash}.html")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)

    return page_hash


def page_read(url):
    page_hash = get_hash(url)
    file_path = os.path.join(PAGE_SAVE_DIR, f"{page_hash}.html")

    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read(), page_hash

    return None, page_hash


def products_link():
    create_table()


    html, page_hash = page_read(category_url)

    if not html:
        html = listing_page_request(category_url)
        page_hash = page_save(category_url, html)

    sel = Selector(text=html)


    products = sel.xpath('//ul[@id="shop-products"]/li[@data-ga-product-url]')

    print("Total Products:", len(products))

    for product in products:

        product_id = product.xpath('./@data-ga-product-id').get()
        product_name = product.xpath('./@data-ga-product-name').get()
        product_price = product.xpath('./@data-ga-product-price').get()
        category = product.xpath('./@data-ga-product-category').get()
        size = product.xpath('./@data-ga-product-variant').get()

        product_link = product.xpath('./@data-ga-product-url').get()
        product_link = urljoin(BASE_URL, product_link)

        image = product.xpath('.//img/@src').get()

        sku = product.xpath('.//p[@class="prodsku"]/text()').get("")
        sku = sku.replace("SKU:", "").strip()

        rsp = product.xpath('.//p[@class="prodrsp"]/text()').get("")
        rsp = rsp.replace("RSP:", "").strip()

        item = {
            "category_url": category_url,
            "product_name": product_name,
            "product_link": product_link,
            "sku": sku,
            "rsp": rsp,
            "size": size,
            "image": image,
            "page_hash": page_hash,
            "status": 0
        }
        insert_data(item)
        print("Inserted:", item["product_name"])


if __name__ == "__main__":
    products_link()