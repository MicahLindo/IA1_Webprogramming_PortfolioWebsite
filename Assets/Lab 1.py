"""
Name: Micah Lindo
ID# 2505275
Tutor: Mr. Howard James
Course: Programming II
Course Code: CMP1025
Date: 2/20/26
"""

# random was imported to be used to generate a free order
import random

#function definition declared to capture the different options
#for the food menu
"""
a. Displays the food menu.
b. Allow the user to select an item.
c. Returns the cost of the selected item.
"""

def add_item_to_order():
    # a while loop was created to capture whenever the user made
    # a mistake and keep asking until an option is selected.
    while True:
        print("1. Burger: $800")
        print("2. Pizza $650")
        print("3. Patty $300")
        print("4. Salad $1000")
        food_menu=input("Please enter your choice: ")
        # if statement used to capture the users option.
        if food_menu == "1":
            # returns 800 if selected
            return 800
        elif food_menu == "2":
            # returns 650 if selected
            return 650
        elif food_menu == "3":
            # returns 300 if selected
            return 300
        elif food_menu == "4":
            # returns 1000 if selected
            return 1000
        else:
            print("incorrect choice")


#function definition declared to capture the different delivery locations.
"""
a. Display the delivery location options.
b. Allow the user to select a location.
c. Returns the cost of the selected location.
"""
def set_delivery_location():
    # a while loop was created to capture whenever the user made
    # a mistake and keep asking until an option is selected.
    while True:
        print("Kingston: $500")
        print("Portmore: $800")
        print("Spanish Town: $1100")
        print("Old Harbour: $1600")
        delivery_location=input("Please enter your choice of location: ")
        # if statement to all the user to select which delivery location
        if delivery_location == "1":
            # returns 500 if selected
            return 500
        elif delivery_location == "2":
            # returns 800 if selected
            return 800
        elif delivery_location == "3":
            # returns 1100 if selected
            return 1100
        elif delivery_location == "4":
            # returns 1600 if selected
            return 1600
        else:
            print("incorrect choice, please try again")


# function definition declared to calculate the total.
def checkout(subtotal):
    """
    a. Check if subtotal meets the minimum requirements.
    b. Calculates tax, base delivery fee, and location fee.
    c. Checks if the user gets a free meal.
    d. Displays the final total when appropriate.
    """
    if subtotal<1500:
        # Check if subtotal meets the minimum requirements.
        print("Error, Subtotal is less than or equal to $1,500, please try again")
    else:
        # Calculates tax, base delivery fee, and location fee.
        base_delivery_fee = 500
        tax_rate=subtotal * 0.1
        total = base_delivery_fee + tax_rate
        final_total = total + subtotal
        # generates a random number between 1 and 20 and stores it in randomnum.
        randomnum = random.randint(1, 20)
        # checks if the user gets a free meal.
        if randomnum == 1:
            total = 0.00
            print("Congratulation, the order is free, the final total is: ", total)
        else:
            # Displays the final total when appropriate.
            print("your total is:",final_total)





costone=0
costtwo=0
subtotal=0
while True:
    # a while loop was create to allow the program to run until the user checks out, or selects
    # 4 to exit
    # Main Menu
    print("#######--------Welcome to our Food Delivery App--------########")
    print("1. Add Item")
    print("2. Set Delivery")
    print("3. Checkout")
    print("4. Exit")
    menu=input("Please enter your choice: ")
    # if statement was created to allow the user to select their option
    if menu == "1":
        # selected value is stored in costone
        costone=add_item_to_order()
    elif menu == "2":
        # selected value is stored in costtwo
        costtwo=set_delivery_location()
    elif menu == "3":
        # calculation for subtotal
        subtotal=costone+costtwo
        checkout(subtotal)
        break
    elif menu == "4":
        print("Thank you for choosing our services, do have a lovely day")
        break

    else:
        print("incorrect choice, please try again")







