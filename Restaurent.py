class fooditem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print(f"Item: {self.name}, Price: {self.price}")
        
class Restaurant:
    R_name = 'Foodies Delight'
    R_location = 'vijaynagar'
    R_mail = 'foodies.delight@example.com'
# restaurent menu

    def __init__(self):
        self.menu = []

    def add_item(self, item):
        self.menu.append(item)

    def display_menu(self):
        print(f"Restaurant: {self.R_name}, Location: {self.R_location}, Email: {self.R_mail}")
        print("Menu:")
        for item in self.menu:
            item.display()
food1 = fooditem('Pizza', 250)
food2 = fooditem('Burger', 150)
food3 = fooditem('Pasta', 200)
food4 = fooditem('Salad', 100)
food5 = fooditem('Ice Cream', 8000)
restaurant = Restaurant()
restaurant.add_item(food1)
restaurant.add_item(food2)
restaurant.add_item(food3)
restaurant.add_item(food4)
restaurant.add_item(food5)
restaurant.display_menu()
# allow customers to select the food items and  and calculate the total bill
selected_items = []
print("Select the food items by entering their names (type 'done' to finish):")
while True:
    item_name = input("Enter item name: ")
    if item_name.lower() == 'done':
        break
    for item in restaurant.menu:
        if item.name.lower() == item_name.lower():
            selected_items.append(item)
            print(f"{item.name} added to your order.")
            break
    else:
        print("Item not found in the menu. Please try again.")

# Calculate the total bill
total_bill = sum(item.price for item in selected_items)
print(f"Total bill: {total_bill}")
