from os import remove
from Guest import *
from utility import *
from Room import *

class Manager:
    def __init__(self):
        self.guests = []
        self.rooms = 10

    def add_guest(self):
        name = input("Enter the guest name: ")
        phone_number = int(input("Enter phone number: "))
        self.guests.append(name)
        print(f"WELCOME TO LEMON TREE PREMIER HOTELS, {name}!")

    def list_guests(self):
        if len(self.guests) == 0:
            print("\nGuest list is empty!")
            return
        else:
            print("\nList of Guests:")
            for guest in self.guests:
                print(f"- {guest}")

    def check_rooms(self):
        available_rooms = self.rooms - len(self.guests)
        if available_rooms <= 0:
            print("Rooms are full!")
        elif available_rooms != 0 and len(self.guests) <= 10:
            print(f"Only {len(self.guests)} rooms are filled out of 10.")

    def remove_guest(self):
        name = input("Enter the name of the guest to remove: ")
        for guest in self.guests:
            if guest == name:
                self.guests.remove(guest)
                print("Guest removed successfully!")
                break
        else:
            print("Guest not found!")

    def price(self):
        print("Price of Deluxe Room is ₹5000 per night.")

    def foods(self):
        food_menu = ["burger", "pizza", "alcohol", "biryani", "butter chicken", "roti", "water bottle", "soft drinks"]
        print("\nFood Menu:")
        print(", ".join(food_menu))
        food = input("Enter the food name: ").lower()
        if food in food_menu:
            print("Food will be delivered in 15 minutes.")
        else:
            print("Please choose only from the menu.")

    def cancel_booking(self):
        if len(self.guests) == 0:
            print("No guests to cancel.")
            return
        name = input("Enter guest name to cancel booking: ")
        if name in self.guests:
            self.guests.remove(name)
            print(f"Booking cancelled for {name}")
        else:
            print("Guest not found in the booking list.")

    def generate_bill(self):
        if len(self.guests) == 0:
            print("No guests to generate bill for.")
            return

        name = input("Enter guest name to generate bill: ")
        if name not in self.guests:
            print("Guest not found.")
            return

        room_cost = 5000  # fixed price
        print(f"Room cost: ₹{room_cost}")
        food_bill = 0
        print("Did the guest order food? (yes/no)")
        choice = input().lower()
        if choice == "yes":
            items = int(input("Enter number of food items ordered: "))
            food_bill = items * 150  # average cost per item
            print(f"Food bill: ₹{food_bill}")
        else:
            print("No food charges applied.")

        total = room_cost + food_bill
        print(f"Total Bill for {name}: ₹{total}")

    def booking_history(self):
        if len(self.guests) == 0:
            print("No bookings yet.")
        else:
            print("\nBooking History:")
            for i, guest in enumerate(self.guests, start=1):
                print(f"{i}) {guest}")
