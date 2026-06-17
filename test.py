import os
import hashlib
import json
import re
from parsel import Selector
from request import page_request
from db import fetch_pending_products, update_status
from db import create_table, insert_data

create_table()

PAGE_SAVE_DIR = "product_pages"

category_url = "https://www.bestwaywholesale.co.uk/bread-cakes"


def join_text(values):
    if not values:
        return None
    text = " ".join(clean_text(v) for v in values if clean_text(v))
    return text if text else None


def clean_list(values):
    if not values:
        return None
    result = [clean_text(x) for x in values if clean_text(x)]
    return result if result else None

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


def clean_text(value):
    if not value:
        return ""
    return " ".join(value.replace("\xa0", " ").split()).strip()


def get_table_value(sel, label):
    value = sel.xpath(
        f'//table[contains(@class,"prodtable")]//tr[th[contains(normalize-space(),"{label}")]]/td//text()'
    ).getall()

    return clean_text(" ".join(value))


def get_section_text(sel, section_name):
    value = sel.xpath(
        f'//div[contains(@class,"accordionButton") and normalize-space()="{section_name}"]'
        f'/following-sibling::div[contains(@class,"accordionContent")][1]//text()'
    ).getall()

    return clean_text(" ".join(value))

def get_section_by_label(tabs, label):
    return tabs.xpath(
        f'.//div[contains(@class,"accordionButton") and contains(normalize-space(.), "{label}")]'
        f'/following-sibling::div[contains(@class,"accordionContent")][1]'
    )


def na(value):
    if value is None:
        return "N/A"

    if isinstance(value, str):
        return value.strip() if value.strip() else "N/A"

    return value

def convert_nutrition_table(nutrition_table):
    if not nutrition_table or len(nutrition_table) < 2:
        return None

    headers = nutrition_table[0]
    headers = [clean_text(h) for h in headers if clean_text(h)]

    if not headers:
        return None

    headers = ["name"] + headers

    result = []
    last_name = None

    for row in nutrition_table[1:]:
        row = [clean_text(x) for x in row if clean_text(x)]

        if not row:
            continue

        # Case: kcal row like ["247kcal", "98kcal"]
        if last_name and len(row) < len(headers):
            item = {}

            item["name"] = last_name

            for i, value in enumerate(row):
                header_index = i + 1

                if header_index < len(headers):
                    item[headers[header_index]] = value

            for h in headers:
                if h not in item:
                    item[h] = None

            result.append(item)
            continue

        # Normal row
        item = {}

        for i, header in enumerate(headers):
            item[header] = row[i] if i < len(row) else None

        if item.get("name"):
            last_name = item["name"]

        result.append(item)

    return result

def parser():
    products = fetch_pending_products()

    print("Pending Products:", len(products))

    for product in products:
        product_id = product["id"]
        product_url = product["product_link"]

        html, page_hash = page_read(product_url)

        if not html:
            html = page_request(product_url)

            if not html:
                continue

            page_hash = page_save(product_url, html)


        sel = Selector(text=html)
        tabs = sel.xpath('//div[@id="prodtabs"]')
        buttons = tabs.xpath('.//div[contains(@class,"accordionButton")]/text()').getall()



        description_section = get_section_by_label(tabs, "Description")
        nutrition_section = get_section_by_label(tabs, "Ingredients/Nutrition")
        other_section = get_section_by_label(tabs, "Other Info")

         # ── Description JSON ─────────────────────────────────────────────────
        description_json = {
            "claims": clean_list(
                description_section.xpath('.//ul/li/text()').getall()
            ),

            "short_description": join_text(
                description_section.xpath('.//span[@itemprop="description"]//text()').getall()
            ),

            "additional_pack_information": join_text(
                description_section.xpath(
                    './/h2[normalize-space()="Additional Pack Information"]/following-sibling::p[1]//text()'
                ).getall()
            ),

            "brand_marketing": join_text(
                description_section.xpath(
                    './/h2[normalize-space()="Brand Marketing"]/following-sibling::p[1]//text()'
                ).getall()
            ),
        }

        # ── Nutrition JSON ───────────────────────────────────────────────────
        rows = nutrition_section.xpath('.//table//tr')
        nutrition_table = []

        for row in rows:
            cells = [
                clean_text(c)
                for c in row.xpath('./th|./td').xpath('normalize-space()').getall()
                if clean_text(c)
            ]

            if cells:
                nutrition_table.append(cells)

        nutrition_json = {
            "ingredients": clean_text(
                " ".join(
                    nutrition_section.xpath(
                        './/h2[contains(normalize-space(.),"Ingredients")]'
                        '/following-sibling::p[1]//text()'
                    ).getall()
                )
            ) or None,

    "nutritional_table": convert_nutrition_table(nutrition_table) or None
}
        # ── Other Info JSON ──────────────────────────────────────────────────
        other_json = {
            "additional_information": clean_list(
                other_section.xpath(
                    './/h2[normalize-space()="Additional Information"]/following-sibling::ul[1]/li/text()'
                ).getall()
            ),

            "preparation_and_usage": join_text(
                other_section.xpath(
                    './/h2[normalize-space()="Preparation and Usage"]/following-sibling::p[1]//text()'
                ).getall()
            ),

            "storage": join_text(
                other_section.xpath(
                    './/h2[normalize-space()="Storage"]/following-sibling::p[1]//text()'
                ).getall()
            ),

            "safety": join_text(
                other_section.xpath(
                    './/h2[normalize-space()="Safety"]/following-sibling::p[1]//text()'
                ).getall()
            ),

            "manufacturers_address": join_text(
                other_section.xpath(
                    './/h2[contains(normalize-space(),"Manufacturer")]/following-sibling::p//text()'
                ).getall()
            ),
        }

        image = sel.xpath('//img[@id="prodimage"]/@src').get("")
        product_name = sel.xpath('//h1[contains(@class,"prodname")]/text()').get("")
        product_size = sel.xpath('//p[contains(@class,"prodsize")]/text()').get("")
        login_required = sel.xpath('//p[contains(@class,"prodlogin")]/a/text()').get("")


        disclaimer = clean_text(
            " ".join(
                sel.xpath('//p[contains(@class,"disclaimer")]//text()').getall()
            )
)
        rsp_raw = get_table_value(sel, "RSP:")
        currency = "£" if "£" in rsp_raw else "N/A"

        price= rsp_raw.replace("£", "").strip() if rsp_raw else "N/A"

        stock_status = "N/A"

        scripts = sel.xpath('//script[contains(text(),"stockStatus")]//text()').getall()

        for script in scripts:
            match = re.search(r'"stockStatus":"(True|False)"', script)

            if match:
                stock_status = "In Stock" if match.group(1) == "True" else "Out of Stock"
                break

        data = {
            "id": product_id,
            "category_url": category_url,

            "product_url": product_url,
            "image_url": na(image),
            "product_name": clean_text(product_name),
            "product_size": clean_text(product_size),
            "login_required": clean_text(login_required),

            "product": na(get_table_value(sel, "Product:")),

            "price": price,
            "currency": currency, 
            "por":na(get_table_value(sel, "POR:")).replace("%", ""),
            "pack_size": na(get_table_value(sel, "Pack Size:")),
            "sku": na(get_table_value(sel, "Product Code:")),
            "retail_ean": na(get_table_value(sel, "Retail EAN:")),
            "vat_rate": na(get_table_value(sel, "Vat Rate:")),
            "brand": na(get_table_value(sel, "Brand:")),
            "stock_status": stock_status,

            "description": json.dumps(description_json, ensure_ascii=False) if description_json else "N/A",

            "ingredients_nutrition": json.dumps(
                nutrition_json,
                ensure_ascii=False
            ) if nutrition_json else None,

            "other_info": json.dumps(
                other_json,
                ensure_ascii=False
            ) if other_json else None ,
            "disclaimer":disclaimer,
            "stock_count": 'N/A',

            "page_hash": page_hash
        }
        insert_data(data)

        update_status(product_id)

        print("Done:", product_url)

        print(json.dumps(data, indent=4, ensure_ascii=False))

        update_status(product_id)
        print("Done:", product_url)


if __name__ == "__main__":
    parser()