from datetime import datetime
import expense_functions

id = 1
while True:
    print(">>>>>>EXPENSE TRACKER<<<<<<")
    print(">>>>>>TRACK YOUR DAILY EXPENSES USING THIS PROGRAM<<<<<<<")
    print(f"1. Add an expense\n"
          f"2. View all expenses\n"
          f"3. Search for an expense\n"
          f"4. Update an existing expense\n"
          f"5. Delete an expense\n"
          f"6. View expense analysis\n"
          f"7. Exit")
    try:
        option = int(input("Select an option from the menu(1-7): "))
        if option < 1 or option > 6:
            print("Enter a valid option from menu(1-7!!)")
            continue
    except ValueError:
         print("Enter a valid option from menu(1-7!!)")
         continue
    if option == 1:
        name = input("Enter the expense's name: ")
        amount = input("How much did it cost? ")
        description = input("Enter the expense's description: ")
        parse =  input("Enter the date it was logged in format YYYY-MM-DD: ")
        try:
            date = datetime.strptime(parse, "%Y-%m-%d")
        except ValueError:
            print("Invalid date!!, enter the date it was logged in format YYYY-MM-DD")
            continue
        category = input("Enter the expense's category: ")
        expense_id = id
        id += 1
        
        print(expense_functions.add_expense(name=name,amount=amount,date=date,id=expense_id,description=description,category=category))
    elif option == 2:
        expenses = expense_functions.view_expenses()
        for expense in expenses:
            print(f"EXPENSE {expense["id"]}")
            for key, value in expense.items():
                print(f"--{key} --{value}")
            
    elif option == 3:
        search_word = input("Enter the expense's name, category or description: ")
        found = expense_functions.search_expense(search_word)
        for expense in found:
            print(f"EXPENSE {expense["id"]}")
            for key, value in expense.items():
                print(f"--{key} --{value}")
            
    elif option == 7:
        break
        
               
    