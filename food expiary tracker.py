import datetime
import os

DATA_FILE = "expiry_data.txt"

#LOAD DATA
def load_data():
    data = []
    if not os.path.exists(DATA_FILE):
        return data
    
    try:
        with open(DATA_FILE, "r") as file:
            for line in file:
                name, category, date = line.strip().split("|")
                data.append({
                    "name": name,
                    "category": category,
                    "expiry": datetime.datetime.strptime(date, "%Y-%m-%d").date()
                })
    except Exception:
        print("Error reading storage! Data may be corrupted.")
    return data

# SAVE DATA
def save_data(data):
    with open(DATA_FILE, "w") as file:
        for item in data:
            file.write(f"{item['name']}|{item['category']}|{item['expiry']}\n")

#ADD ITEM
def add_item(data):
    try:
        name = input("Enter item name: ").strip().lower()
        category = input("Category (food/medicine/other): ").strip().lower()
        expiry = input("Enter expiry date (YYYY-MM-DD): ").strip()

        expiry_date = datetime.datetime.strptime(expiry, "%Y-%m-%d").date()

        # Use set to prevent duplicates
        nameset = {item["name"] for item in data}
        if name in nameset:
            print("Item already exists, updating expiry instead.")
            for item in data:
                if item["name"] == name:
                    item["expiry"] = expiry_date
        else:
            data.append({"name": name, "category": category, "expiry": expiry_date})
        
        save_data(data)
        print("Item saved successfully!")

    except ValueError:
        print("Invalid date format! Use YYYY-MM-DD.")
    except Exception as e:
        print("Unexpected error:", e)

#VIEW ALL ITEMS
def view_items(data):
    if not data:
        print("No items found!")
        return
    
    sorted_list = sorted(data, key=lambda x: x["expiry"])
    print("\nITEMS (Soonest Expiry First):")
    for item in sorted_list:
        print(f"- {item['name'].title()} ({item['category']}) → Expires: {item['expiry']}")
    print()

# ALERT NEAR EXPIRY
def alert_expiry(data):
    if not data:
        print(" No items found!")
        return
    
    today = datetime.date.today()
    print("\n NEAR EXPIRY ITEMS (Within 5 Days):")
    found = False
    for item in data:
        if (item["expiry"] - today).days <= 5:
            found = True
            print(f"{item['name'].title()} expiring on {item['expiry']}")
    if not found:
        print("No near-expiry items!")

#SEARCH ITEM 
def search_item(data):
    key = input("Search item name: ").strip().lower()
    for item in data:
        if item["name"] == key:
            print(f" Found → {item['name'].title()} expires on {item['expiry']}")
            return
    print("Item not found!")

#DELETE ITEM
def delete_item(data):
    key = input("Enter item name to delete: ").strip().lower()
    before = len(data)
    data[:] = [i for i in data if i["name"] != key]
    
    if len(data) < before:
        save_data(data)
        print("Item deleted.")
    else:
        print("Item not found!")

#MAIN MENU
def main():
    data = load_data()
    while True:
        print("EXPIRY TRACKER MENU")
        print("1. Add Item")
        print("2. View All Items")
        print("3. Show Near Expiry")
        print("4. Search Item")
        print("5. Delete Item")
        print("6. Exit")
        choice = input("Choose option: ")

        if choice == "1":
            add_item(data)
        elif choice == "2":
            view_items(data)
        elif choice == "3":
            alert_expiry(data)
        elif choice == "4":
            search_item(data)
        elif choice == "5":
            delete_item(data)
        elif choice == "6":
            print("Exiting... Stay safe & don’t let items expire!")
            break
        else:
            print("Invalid option! Try again.")

main()
