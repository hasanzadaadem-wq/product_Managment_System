import csv

FILE_NAME = "products.csv"


# CSV faylından məlumatları oxumaq
def read_csv():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            products = []

            for row in reader:
                products.append({
                    "id": int(row["id"]),
                    "name": row["name"],
                    "price": float(row["price"]),
                    "quantity": int(row["quantity"])
                })

            return products

    except FileNotFoundError:
        return []

    except (ValueError, KeyError):
        print("CSV faylinda məlumat formati yanlişdır!")
        return []


def write_csv(products):
    fieldnames = ["id", "name", "price", "quantity"]

    with open(
        FILE_NAME,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(products)

    print("Məlumatlar CSV faylina yazildi!")


def show_csv():
    products = read_csv()

    if not products:
        print("CSV faylinda məhsul yoxdur!")
        return

    print("\n========== CSV PRODUCTS ==========")

    for product in products:
        print(
            f"ID: {product['id']} | "
            f"Ad: {product['name']} | "
            f"Qiymət: {product['price']} AZN | "
            f"Say: {product['quantity']}"
        )


def add_csv_product():
    products = read_csv()

    try:
        name = input("Məhsulun adini daxil edin: ")
        price = float(input("Qiyməti daxil edin: "))
        quantity = int(input("Sayi daxil edin: "))

        if not name.strip() or price < 0 or quantity < 0:
            print("Məlumatlar düzgün daxil edilməyib!")
            return

    except ValueError:
        print("Düzgün məlumat daxil edin!")
        return

    product_id = max(
        [product["id"] for product in products],
        default=0
    ) + 1

    product = {
        "id": product_id,
        "name": name,
        "price": price,
        "quantity": quantity
    }

    products.append(product)

    write_csv(products)


def csv_to_json():
    from database import save_products

    products = read_csv()

    save_products(products)

    print("CSV məlumatlari JSON faylina köçürüldü!")