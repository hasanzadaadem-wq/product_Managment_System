from database import load_products, save_products


def add_product():
    products = load_products()

    name = input("Məhsulun adini daxil edin: ")

    try:
        price = float(input("Məhsulun qiymətini daxil edin: "))
        quantity = int(input("Məhsulun sayini daxil edin: "))

        if price < 0 or quantity < 0:
            print("Qiymət və say mənfi ola bilməz!")
            return

    except ValueError:
        print("Düzgün rəqəm daxil edin!")
        return

    if not name.strip():
        print("Məhsulun adi boş ola bilməz!")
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

    save_products(products)

    print("Məhsul uğurla əlavə edildi!")


def show_products():
    products = load_products()

    if not products:
        print("Məhsul yoxdur!")
        return

    print("\n========== PRODUCTS ==========")

    for product in products:
        print(f"""
ID: {product['id']}
Ad: {product['name']}
Qiymət: {product['price']} AZN
Say: {product['quantity']}
-------------------------------
""")


def search_product():
    products = load_products()

    try:
        product_id = int(input("Axtarilan məhsulun ID-sini daxil edin: "))
    except ValueError:
        print("ID rəqəm olmalidir!")
        return

    for product in products:
        if product["id"] == product_id:
            print("\nMəhsul tapildi!")
            print(f"ID: {product['id']}")
            print(f"Ad: {product['name']}")
            print(f"Qiymət: {product['price']} AZN")
            print(f"Say: {product['quantity']}")
            return

    print("Məhsul taplmadi!")


def delete_product():
    products = load_products()

    try:
        product_id = int(input("Silinəcək məhsulun ID-sini daxil edin: "))
    except ValueError:
        print("ID rəqəm olmalidir!")
        return

    new_products = [
        product for product in products
        if product["id"] != product_id
    ]

    if len(products) == len(new_products):
        print("Məhsul tapilmadi!")
        return

    save_products(new_products)

    print("Məhsul uğurla silindi!")


def update_product():
    products = load_products()

    try:
        product_id = int(input("Yenilənəcək məhsulun ID-sini daxil edin: "))
    except ValueError:
        print("ID rəqəm olmalidi!")
        return

    for product in products:
        if product["id"] == product_id:

            print("Yeni məlumatlari daxil edin:")

            name = input("Yeni ad: ")

            try:
                price = float(input("Yeni qiymət: "))
                quantity = int(input("Yeni say: "))

                if price < 0 or quantity < 0:
                    print("Qiymət və say mənfi ola bilməz!")
                    return

            except ValueError:
                print("Düzgün rəqəm daxil edin!")
                return

            if not name.strip():
                print("Məhsulun adi boş ola bilməz!")
                return

            product["name"] = name
            product["price"] = price
            product["quantity"] = quantity

            save_products(products)

            print("Məhsul yeniləndi!")
            return

    print("Məhsul tapilmadi!")


def filter_products():
    products = load_products()

    try:
        max_price = float(input("Maksimum qiyməti daxil edin: "))

        if max_price < 0:
            print("Qiymət mənfi ola bilməz!")
            return

    except ValueError:
        print("Düzgün qiymət daxil edin!")
        return

    filtered_products = [
        product for product in products
        if product["price"] <= max_price
    ]

    if not filtered_products:
        print("Uyğun məhsul tapilmadi!")
        return


    for product in filtered_products:
        print(
            f"ID: {product['id']} | "
            f"Ad: {product['name']} | "
            f"Qiymət: {product['price']} AZN | "
            f"Say: {product['quantity']}"
        )