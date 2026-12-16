
import requests
from external_api import search_product, search_product_by_name

BASE_URL = "http://127.0.0.1:5000/inventory"


def view_inventory():
    try:
        response = requests.get(BASE_URL, timeout=5)
        response.raise_for_status()

        products = response.json()

        print("\n========== INVENTORY ==========")

        for product in products:
            print(f"""
ID: {product['id']}
Name: {product['name']}
Brand: {product['brand']}
Price: KSh {product['price']}
Quantity: {product['quantity']}
Category: {product['category']}
-------------------------------
""")

    except requests.RequestException as error:
        print(f"Unable to retrieve inventory: {error}")


def add_product():
    print("\n========== ADD PRODUCT ==========")

    product = {
        "name": input("Product name: "),
        "brand": input("Brand: "),
        "barcode": input("Barcode: "),
        "price": float(input("Price: ")),
        "quantity": int(input("Quantity: ")),
        "category": input("Category: ")
    }

    try:
        response = requests.post(BASE_URL, json=product, timeout=5)
        print(response.json())
        print(f"Status: {response.status_code}")

    except requests.RequestException as error:
        print(f"Error adding product: {error}")


def update_product():
    product_id = input("Enter product ID: ")

    print("1. Update price")
    print("2. Update quantity")

    choice = input("Choose an option: ")

    if choice == "1":
        data = {"price": float(input("New price: "))}
    elif choice == "2":
        data = {"quantity": int(input("New quantity: "))}
    else:
        print("Invalid choice.")
        return

    try:
        response = requests.patch(
            f"{BASE_URL}/{product_id}",
            json=data,
            timeout=5
        )
        print(response.json())

    except requests.RequestException as error:
        print(f"Update failed: {error}")


def delete_product():
    product_id = input("Enter product ID to delete: ")

    try:
        response = requests.delete(
            f"{BASE_URL}/{product_id}",
            timeout=5
        )
        print(response.json())

    except requests.RequestException as error:
        print(f"Deletion failed: {error}")


def find_external_product():
    print("\n1. Search by barcode")
    print("2. Search by product name")

    choice = input("Choose search method: ")

    if choice == "1":
        barcode = input("Enter barcode: ")
        product = search_product(barcode)

        if product:
            print("\nProduct found:")
            print(product)

            add = input("Add this product to inventory? (y/n): ")

            if add.lower() == "y":
                add_external_product(product)

    elif choice == "2":
        name = input("Enter product name: ")
        products = search_product_by_name(name)

        for index, product in enumerate(products, start=1):
            print(f"\n{index}. {product}")

        if products:
            choice = input("Enter product number to add, or 0 to cancel: ")

            if choice.isdigit():
                index = int(choice)

                if 1 <= index <= len(products):
                    add_external_product(products[index - 1])


def add_external_product(product):
    inventory_product = {
        "name": product["name"],
        "brand": product["brand"],
        "barcode": product["barcode"],
        "price": float(input("Enter selling price (KSh): ")),
        "quantity": int(input("Enter stock quantity: ")),
        "category": product["category"]
    }

    try:
        response = requests.post(
            BASE_URL,
            json=inventory_product,
            timeout=5
        )
        print(response.json())

    except requests.RequestException as error:
        print(f"Unable to add product: {error}")


def main():
    while True:
        print("""
=================================
    INVENTORY MANAGEMENT SYSTEM
=================================

1. View inventory
2. Add product
3. Update product
4. Delete product
5. Search OpenFoodFacts
6. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_inventory()
        elif choice == "2":
            add_product()
        elif choice == "3":
            update_product()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            find_external_product()
        elif choice == "6":
            print("Exiting inventory system.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
