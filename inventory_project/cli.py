import requests

BASE_URL = "http://127.0.0.1:5000"

def menu():
    print("\nInventory System")
    print("1. View all items")
    print("2. Add item")
    print("3. Update item")
    print("4. Delete item")
    print("5. Exit")

def view_items():
    res = requests.get(f"{BASE_URL}/inventory")
    print(res.json())

def add_item():
    barcode = input("Enter barcode: ")
    price = input("Enter price: ")
    stock = input("Enter stock: ")

    data = {
        "barcode": barcode,
        "price": float(price),
        "stock": int(stock)
    }

    res = requests.post(f"{BASE_URL}/inventory", json=data)
    print(res.json())

def update_item():
    item_id = input("Enter item ID: ")
    price = input("New price: ")
    stock = input("New stock: ")

    data = {
        "price": float(price),
        "stock": int(stock)
    }

    res = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=data)
    print(res.json())

def delete_item():
    item_id = input("Enter item ID: ")
    res = requests.delete(f"{BASE_URL}/inventory/{item_id}")
    print(res.json())

while True:
    menu()
    choice = input("Choose: ")

    if choice == "1":
        view_items()
    elif choice == "2":
        add_item()
    elif choice == "3":
        update_item()
    elif choice == "4":
        delete_item()
    elif choice == "5":
        break