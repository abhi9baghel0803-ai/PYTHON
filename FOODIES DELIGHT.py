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
    
    def __init__(self):
        self.menu = []
        
    def add_item(self, item):
        self.menu.append(item)

    def display_menu(self):
        print(f"Restaurant: {self.R_name}, Location: {self.R_location}, Email: {self.R_mail}")
        print("Menu:")
        for item in self.menu:
            item.display() 
food1 = fooditem('1. Pizza', 250)  
food2 = fooditem('2. Burger', 150)
food3 = fooditem('3. Pasta', 200)
food4 = fooditem('4. Salad', 100)
food5 = fooditem('5. Ice Cream', 80) 
restaurant = Restaurant()
restaurant.add_item(food1)
restaurant.add_item(food2)
restaurant.add_item(food3)
restaurant.add_item(food4)
restaurant.add_item(food5)
restaurant.display_menu()

choices = {
    '1': food1,
    '2': food2,
    '3': food3,
    '4': food4,
    '5': food5
}
print("Select the food items by entering their numbers (type 'done' to finish):")
total_bill = 0
while True:
    choice = input("Enter the number of the food item: ")
    if choice.lower() == 'done':
        print('Retail Invoice')
        print('Restaurant Name:', restaurant.R_name)
        print('Restaurant Location:', restaurant.R_location)
        print('Restaurant Email:', restaurant.R_mail)
        print('Items Ordered:')
        for item in restaurant.menu:
            print(f"{item.name} - Price: {item.price}") 
            print(f"Quantity: {quantity}, Total Price: {item.price * quantity}")
        print('TOTAL BILL =', total_bill)
        break
    if choice == '1' or choice == '2' or choice == '3' or choice == '4' or choice == '5':
        
        item = choices[choice]
        quantity = int(input(f"Enter the quantity of {item.name}: "))
        total_price = item.price * quantity
        total_bill += total_price
        print(f"Total price for {quantity} {item.name}: {total_price}")
    else:
        print("Invalid choice. Please select a valid food item.")
    
    
