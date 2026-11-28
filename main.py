from product import (
    add_product,
    show_products,
    search_product,
    delete_product,
    update_product,
    filter_products
)

from database import load_products

from csv_operations import (
    read_csv,
    write_csv,
    show_csv,
    add_csv_product,
    csv_to_json
)


def menu():

    while True:

        print("================================")
        print("       PRODUCT MANAGEMENT      ")
        print("================================")

        print("1. Məhsul əlavə et")
        print("2. Bütün məhsullari göstər")
        print("3. Məhsul axtar")
        print("4. Məhsul sil")
        print("5. Məhsulu yenilə")
        print("6. Qiymətə görə filter et")

        print("--------------------------------")

        print("0. Proqramdan çix")
  


        choice = input("Seçiminizi daxil edin: ")

        if choice == "1":
            add_product()

        elif choice == "2":
            show_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            delete_product()

        elif choice == "5":
            update_product()

        elif choice == "6":
            filter_products()

        elif choice == "7":
            products = load_products()
            write_csv(products)

        elif choice == "8":
            show_csv()

        elif choice == "9":
            add_csv_product()

        elif choice == "10":
            csv_to_json()

        elif choice == "0":
            print("Proqramdan çixilir...")
            break

        else:
            print("Yanliş seçim! Yenidən cəhd edin.")


if __name__ == "__main__":
    menu()