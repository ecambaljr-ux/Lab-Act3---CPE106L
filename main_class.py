class Item:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity
        self.status = "In Stock"

    
    def mark_out_of_stock(self):
        self.quantity = 0
        self.status = "Out of Stock"


class Inventory:
    def __init__(self, category_name):
        self.category_name = category_name
        self.item_list = [] # List to store Item objects

    
    def add_item(self, item):
        self.item_list.append(item)
        print(f"Added '{item.name}' to the system.")

    
    def show_inventory(self):
        print(f"\n--- {self.category_name} Inventory ---")
        for item in self.item_list:
            print(f"Item: {item.name} | Qty: {item.quantity} | Status: {item.status}")
        print("---------------------------------\n")