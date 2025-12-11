import json
from pathlib import Path
from typing import Dict, List

DATA_FILE = Path("inventory.json")

def load_inventory() -> List[Dict]:
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return []

def save_inventory(items: List[Dict]) -> None:
    DATA_FILE.write_text(json.dumps(items, indent=2), encoding="utf-8")

def add_item(items: List[Dict]) -> None:
    name = input("Item name: ")
    qty = int(input("Quantity: "))
    items.append({"name": name, "qty": qty})
    save_inventory(items)
    print("Item added.")

def list_items(items: List[Dict]) -> None:
    if not items:
        print("No items in inventory.")
        return
    for i, item in enumerate(items, start=1):
        print(f"{i}. {item['name']} (qty={item['qty']})")

def remove_item(items: List[Dict]) -> None:
    list_items(items)
    if not items:
        return
    idx = int(input("Enter item number to remove: "))
    if 1 <= idx <= len(items):
        removed = items.pop(idx - 1)
        save_inventory(items)
        print(f"Removed: {removed['name']}")
    else:
        print("Invalid selection.")

def main():
    items = load_inventory()
    while True:
        print("\nInventory Menu")
        print("1. List items")
        print("2. Add item")
        print("3. Remove item")
        print("4. Quit")
        choice = input("Choice: ").strip()
        if choice == "1":
            list_items(items)
        elif choice == "2":
            add_item(items)
        elif choice == "3":
            remove_item(items)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()