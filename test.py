from main_class import Item, Inventory

#test 1:
print("Running Test Case 1: Adding items...")
my_inventory = Inventory("Engineering Supplies")

item1 = Item("Scientific Calculator", 5)
item2 = Item("Drafting Paper", 50)
item3 = Item("0.5mm Lead", 2)

my_inventory.add_item(item1)
my_inventory.add_item(item2)
my_inventory.add_item(item3)

#test 2:
print("\nRunning Test Case 2: Showing current inventory...")
my_inventory.show_inventory()

#test 3:
print("Running Test Case 3: Updating stock status...")
item3.mark_out_of_stock() # Oh no, we ran out of lead!
print(f"Updated {item3.name} status.")

#final output: 
my_inventory.show_inventory()