#  Unit: 2 | Question: 2.1

from billing_utils import format_invoice


def main() -> None:
    inventory = {
        "P101": {"name": "USB-C Cable", "price": 299.0, "stock": 25, "category": "Electronics"},
        "P102": {"name": "Notebook", "price": 120.0, "stock": 40, "category": "Stationery"},
        "P103": {"name": "Desk Lamp", "price": 1450.0, "stock": 10, "category": "Electronics"},
        "P104": {"name": "Coffee Mug", "price": 350.0, "stock": 15, "category": "Kitchen"},
    }
    promo_categories = {"Electronics", "Fitness"}
    cart = []

    while True:
        print("\nInventory:")
        for code, info in inventory.items():
            print(f"  {code}: {info['name']} | Rs.{info['price']} | Stock: {info['stock']} | {info['category']}")

        code = input("Enter product code to add (or 'done'): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("Unknown code.")
            continue

        try:
            qty = int(input("Quantity: ").strip())
        except ValueError:
            print("Invalid quantity.")
            continue

        if qty <= 0 or qty > inventory[code]["stock"]:
            print("Insufficient or invalid stock.")
            continue

        inventory[code]["stock"] -= qty
        cart.append({"code": code, "qty": qty})

    if cart:
        print("\n" + format_invoice(cart, inventory, promo_categories))
    else:
        print("Cart is empty.")


if __name__ == "__main__":
    main()