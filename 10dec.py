#Q1. Movie Ticket Booking System (Easy – 5 Marks)
#Create a Python program for a movie ticket booking system.
#1.Accept the following details from the user:
#Customer Name
#Number of Tickets
#Ticket Price
#2.Calculate and display the total ticket cost.
#Handle the following errors using exception handling:
#Customer name should not be empty.
#Number of tickets should be greater than 0.
#Ticket price should be greater than 0.
#Invalid input type

try:
    name = input("Enter Customer Name: ")
    if not name.isalpha():
        raise ValueError("not characters")
    tickets = int(input("Enter Number of Tickets: "))
    if tickets <= 0:
        raise ValueError("Number of tickets should be greater than 0.")
    price = float(input("Enter Ticket Price: "))
    if price <= 0:
        raise ValueError("Ticket price should be greater than 0.")
    total = tickets * price
    print("Movie Ticket Booking")
    print("Customer Name:", name)
    print("Number of Tickets:", tickets)
    print("Ticket Price:", price)
    print("Total Ticket Cost:", total)
    
except ValueError as e:
    print("Error:", e)
except Exception:
    print("Invalid input type.")
