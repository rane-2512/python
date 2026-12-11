#Q3. Online Shopping Order Management System (Difficult – 8 Marks)
#Create a Python program for an online shopping order system.
#1.Create a class named Order with:
#Order ID
#Product Name
#Quantity
#Available Stock
#Create the following methods:
#place_order()
#update_stock()
#display_order()
#Handle the following exceptions:
#Invalid Order ID
#Quantity less than or equal to zero
#Ordered quantity greater than available stock
#Create two threads:
#Order Processing Thread
#Stock Update Thread
#Display the updated stock after order processing.

import threading
class Order:
    def __init__(self, order_id, product_name, quantity, stock):
        self.order_id = order_id
        self.product_name = product_name
        self.quantity = quantity
        self.stock = stock
    
    def place_order(self):
        print("\n----- Order Processing -----")
        print("Order ID:", self.order_id)
        print("Product Name:", self.product_name)
        print("Quantity:", self.quantity)
        
        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if self.quantity > self.stock:
            raise ValueError("Out of Stock.")
        print("Order placed successfully!")

 
    def update_stock(self):
        print("\n----- Stock Update -----")
        self.stock = self.stock - self.quantity
        print("Stock updated successfully!")
        
    
    def display_order(self):
        print("\n----- Order Details -----")
        print("Order ID:", self.order_id)
        print("Product Name:", self.product_name)
        print("Ordered Quantity:", self.quantity)
        print("Available Stock:", self.stock)
try:
   
    oid = input("Enter Order ID: ")
    if not oid.isdigit():
        raise ValueError("Invalid Order ID. Please enter numeric ID.")
    product = input("Enter Product Name: ")
    if product.strip() == "":
        raise ValueError("Product Name should not be empty.")
    if product.isdigit():
        raise ValueError("Product ID should be valid")
    qty = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))
    
    order = Order(oid, product, qty, stock)
    t1 = threading.Thread(target=order.place_order)
    t2 = threading.Thread(target=order.update_stock)
    # Start threads
    t1.start()
    t1.join()
    if qty > 0 and qty <= stock:
        t2.start()
        t2.join()
        # Display updated stock
        order.display_order()
except ValueError as e:
    print("Error:", e)
except Exception as e:
    print("Unexpected Error:", e)
