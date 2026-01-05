
food = [
    {"description": "Lunch", "amount": 15.0, "date": "2023-10-01"},
]

transport = [
    {"description": "Bus fare", "amount": 5.0, "date": "2023-10-01"},
]

rent = [
    {"description": "Lunch", "amount": 15.0, "date": "2023-10-01"},
]

data = [
    {"description": "Lunch", "amount": 15.0, "date": "2023-10-01"},
]

entertainment = [
    {"description": "Lunch", "amount": 15.0, "date": "2023-10-01"},
]

def main_menu():
    print("Expense Tracker Application")
    print("-------------------------------")
    print("1. Add Expense")
    print("2. Edit an Expense")
    print("3. View Expenses")
    print("4. Delete Expense")
    print("5. Income Tracking")
    print("6. Exit")

while True:
    main_menu()    
    uP = input("")
    if uP == "6":
        break

    if uP == "1":
        category = input("Enter category (Food, Transport, Rent, Data, Entertainment): ")
        description = input("Enter description: ")
        amount = float(input("Enter amount: "))
        date = input("Enter date (YYYY-MM-DD): ")
        expense = {"description": description, "amount": amount, "date": date}
        if category.lower() == "food":
            food.append(expense)
        elif category.lower() == "transport":
            transport.append(expense)
        elif category.lower() == "rent":
            rent.append(expense)
        elif category.lower() == "data":
            data.append(expense)
        elif category.lower() == "entertainment":
            entertainment.append(expense)
        else:
            print("Invalid category!")
            continue


    elif uP == "3":
        uP = input("Enter category to view: ")
        if uP == "food":
                print(food)
        elif uP == "transport":
                print(transport)
        elif uP == "rent":
                print(rent)
        elif uP == "data":
                print(data)
        elif uP == "entertainment":
                print(entertainment)

    elif uP == "4":
        pass  # Delete expense functionality to be implemented

    elif uP == "5":
        pass  # Income tracking functionality to be implemented

    elif uP == "2":
        pass  # Edit expense functionality to be implemented

    else:
        print("Invalid option! Please try again.")
