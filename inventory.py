
class Inventory:
    def __init__(self):
        self.inventory = {}

    # Add a new item
    def add_item(self, item_id, item_name, stock_count, price):
        self.inventory[item_id] = {
            "item_name": item_name, 
            "stock_count": stock_count,
            "price": price
        }

    # Update an existing item
    def update_item(self, item_id, item_name=None, stock_count=None, price=None):
        if item_id in self.inventory:
            if item_name is not None:
                self.inventory[item_id]["item_name"] = item_name

            if stock_count is not None:
                self.inventory[item_id]["stock_count"] = stock_count

            if price is not None:
                self.inventory[item_id]["price"] = price

            print("Item updated successfully.")
        else: 
            print("Item not found.")

    # Check item details 
    def check_item_details(self, item_id):
        if item_id in self.inventory: 
            print(self.inventory[item_id])
        else: 
            print("Item not found.")

# Testing the class

# By creating an inventory object
store = Inventory()

# Add items
store.add_item(101, "Laptop", 10, 75000)
store.add_item(102, "Mouse", 25, 1500)

# Check item details 
store.check_item_details(101)

# Update an item
store.update_item(101, stock_count=15, price=72000)

# Check updated details
store.check_item_details(101)




