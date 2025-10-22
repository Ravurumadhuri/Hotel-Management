from Manager import *
print("WELCOME TO LEMON TREE PREMIER")
print("PLEASE CHOOSE THE SERVICE")

class OperationsManager:
    def __init__(self):
        self.manager = Manager()

    def print_menu(self):
        print("\nProgram Options: ")
        options = [
            '1) Add guest',
            '2) List guests',
            '3) Available rooms',
            '4) Remove guest',
            '5) Price of room',
            '6) Select food from the menu ["burger","pizza","alcohol","biryani","butter chicken","roti","water bottle","soft drinks"]',
            '7) Exit the program',
            '8) Cancel room booking',
            '9) Generate bill',
            '10) Show booking history'
        ]
        print('\n'.join(options))
        return self.get_choice(len(options))

    def get_choice(self, num_options):
        msg = f"Enter your choice from 1 to {num_options}\n"
        return input_is_valid(msg, 1, num_options)

    def run(self):
        while True:
            choice = self.print_menu()

            if choice == 1:
                self.manager.add_guest()
            elif choice == 2:
                self.manager.list_guests()
            elif choice == 3:
                self.manager.check_rooms()
            elif choice == 4:
                self.manager.remove_guest()
            elif choice == 5:
                self.manager.price()
            elif choice == 6:
                self.manager.foods()
            elif choice == 7:
                print("Thank you for visiting Lemon Tree Premier! Goodbye!")
                break
            elif choice == 8:
                self.manager.cancel_booking()
            elif choice == 9:
                self.manager.generate_bill()
            elif choice == 10:
                self.manager.booking_history()

ob = OperationsManager()
ob.run()
