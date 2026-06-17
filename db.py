import pymysql
from datetime import datetime,timezone

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "actowiz",
    "database": "bestway_db",
    "charset": "utf8mb4"
}

ts = datetime.now(timezone.utc).strftime("%Y-%d-%mT%H:%M:%SZ")

# def create_table():
#     con = pymysql.connect(**DB_CONFIG)
#     cur = con.cursor()

#     cur.execute("""
#         CREATE TABLE IF NOT EXISTS bestway_product_links (
#             id INT AUTO_INCREMENT PRIMARY KEY,
#             category_url TEXT,
#             product_name VARCHAR(255),
#             product_link TEXT,
#             sku VARCHAR(100),
#             rsp VARCHAR(100),
#             size VARCHAR(100),
#             image TEXT,
#             page_hash VARCHAR(100),
#             status INT DEFAULT 0,
#             created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#         )
#     """)

#     con.commit()
#     cur.close()
#     con.close()


def insert_data(data):
    con = pymysql.connect(**DB_CONFIG)
    cur = con.cursor()

    cur.execute("""
        INSERT INTO bestway_product_links
        (category_url, product_name, product_link, sku, rsp, size, image, page_hash, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        data.get("category_url"),
        data.get("product_name"),
        data.get("product_link"),
        data.get("sku"),
        data.get("rsp"),
        data.get("size"),
        data.get("image"),
        data.get("page_hash"),
        data.get("status", 0)
    ))

    con.commit()
    cur.close()
    con.close()

def fetch_pending_products(limit=60):
    con = pymysql.connect(**DB_CONFIG)
    cur = con.cursor(pymysql.cursors.DictCursor)

    cur.execute("""
        SELECT id, product_link
        FROM bestway_product_links
        WHERE status = 0
        LIMIT %s
    """, (limit,))

    data = cur.fetchall()

    cur.close()
    con.close()

    return data

def fetch_pending_products(limit=60):
    con = pymysql.connect(**DB_CONFIG)
    cur = con.cursor(pymysql.cursors.DictCursor)

    cur.execute("""
        SELECT id, product_link
        FROM bestway_product_links
        WHERE status = 0
        LIMIT %s
    """, (limit,))

    data = cur.fetchall()

    cur.close()
    con.close()

    return data


def update_status(id):
    con = pymysql.connect(**DB_CONFIG)
    cur = con.cursor()

    cur.execute("""
        UPDATE bestway_product_links
        SET status = 1
        WHERE id = %s
    """, (id,))

    con.commit()

    cur.close()
    con.close()

def create_table():
    con = pymysql.connect(**DB_CONFIG)
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS bestway_product_details1 (
            id INT AUTO_INCREMENT PRIMARY KEY,
            category_url TEXT,

            product_url TEXT,
            image_url TEXT,

            product_name TEXT,
            product_size VARCHAR(255),
    

            product TEXT,
            price VARCHAR(100),
            currency VARCHAR(100),
            por VARCHAR(100),
            pack_size VARCHAR(255),
            sku VARCHAR(100),
            retail_ean VARCHAR(100),
            vat_rate VARCHAR(100),
            brand VARCHAR(255),
            stock_status varchar(100),

            description LONGTEXT,
            ingredients_nutrition LONGTEXT,
            other_info LONGTEXT,
            disclaimer Text,
            stock_count Text,

            page_hash VARCHAR(100),

            timestemp TEXT
                )
    """)

    con.commit()
    cur.close()
    con.close()


def insert_data(data):
    con = pymysql.connect(**DB_CONFIG)
    cur = con.cursor()

    ts = datetime.now(timezone.utc).strftime("%Y-%d-%mT%H:%M:%SZ")


    cur.execute("""
        INSERT INTO bestway_product_details1
        (
            category_url,
            product_url,
            image_url,
            product_name,
            product_size,
    
            product,
            price,
            currency,
            por,
            pack_size,
            sku,
            retail_ean,
            vat_rate,
            brand,
            stock_status,
            description,
            ingredients_nutrition,
            other_info,
            disclaimer,
            stock_count,
            page_hash,
            timestemp
        )
        VALUES
        (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s,%s,%s,%s,%s,%s
        )
    """, (
        data.get("category_url"),
        data.get("product_url"),
        data.get("image_url"),
        data.get("product_name"),
        data.get("product_size"),
    
        data.get("product"),
        data.get("price"),
        data.get("currency"),
        data.get("por"),
        data.get("pack_size"),
        data.get("sku"),
        data.get("retail_ean"),
        data.get("vat_rate"),
        data.get("brand"),
        data.get("stock_status"),

        data.get("description"),
        data.get("ingredients_nutrition"),
        data.get("other_info"),
        data.get("disclaimer"),
        data.get("stock_count"),

        data.get("page_hash"),
        ts
    ))

    con.commit()
    cur.close()
    con.close()