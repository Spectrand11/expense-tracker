from datetime import datetime
import expense_functions
import storage
import sys

expenses = storage.load_expense()    
if expenses == None:
    print("Malformed data records!!")
    sys.exit()
else:
    expense_functions.expenses = expenses

next_id = 1

for expense in expense_functions.expenses:
    if expense["id"] >= next_id:
        next_id = expense["id"] +1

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
        if option < 1 or option > 7:
            print("Enter a valid option from menu(1-7!!)")
            continue
    except ValueError:
         print("Enter a valid option from menu(1-7!!)")
         continue
    if option == 1:
        name = input("Enter the expense's name: ")
        if name.strip() == "":
            print("Enter a valid name!!")
            continue
        try:
            amount = int(input("How much did it cost? "))
        except ValueError:
            print("Enter a valid amount!!")
            continue
        description = input("Enter the expense's description: ")
        if description.strip() == "":
            print("Enter a valid description!!")
            continue
        parse =  input("Enter the date it was logged in format YYYY-MM-DD: ")
        try:
            date = datetime.strptime(parse, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date!!, enter the date it was logged in format YYYY-MM-DD")
            continue
        category = input("Enter the expense's category: ")
        if category.strip() == "":
            print("Enter a valid category!!")
            continue
        expense_id = next_id
        next_id += 1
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
    
    elif option == 4:
        try:
            update_id = int(input("Enter the id of the item you want to update: "))
        except ValueError:
            print("Enter a valid id!!")    
            continue
        update_expense = expense_functions.find_expense(update_id)
        if update_expense == None:
            print("Expense with the id was not found, view all expenses and try again!!")
            continue
        else:
            for key, value in update_expense.items():
                print(f"--{key} --{value}")
        try:
            field = int(input(
                          "1. Name\n"
                          "2. Amount\n"
                          "3. Description\n"
                          "4. Category\n"
                          "Enter the field you want update(1-4): "))
            if field < 1 or field > 4:
                print("Enter a valid field(1-4)!!")
                continue
                    
        except ValueError:
            print("Enter a valid field(1-4)!!")
            continue
        if field == 1:
            new_name = input("Enter the new name here: ")
            print(expense_functions.update_field(id=update_id,field="name",new_entry=new_name))
        elif field == 2:
            try:
                new_amount = int(input("Enter the new amount here: "))
                print(expense_functions.update_field(id=update_id,field="amount",new_entry=new_amount))    
            except ValueError:
                print("Enter a valid amount!!")
                continue
        elif field == 3:
            new_desc = input("Enter the new description here: ")
            print(expense_functions.update_field(id=update_id,field="description",new_entry=new_desc))    
        elif field == 4:
            new_cat = input("Enter the new category here: ")
            print(expense_functions.update_field(id=update_id,field="category",new_entry=new_cat))    
        
    elif option == 5:
        try:
            delete_id = int(input("Enter the id of the item you want to delete: "))
        except ValueError:
            print("Enter a valid id!!")
            continue
        try:
            action = int(input("Do you want to proceed with deleting this activity, enter 1 if yes and 2 if no: "))
        except ValueError:
            print("Enter 1 if yes and 2 if no!!")
            continue
        if action < 1 or action > 2:
            print("Enter 1 if yes and 2 if no!!")
        elif action == 2:
            continue
        else:
            print(expense_functions.delete_expense(delete_id))
            
            
    elif option == 6:
        high_name, low_name, total, maximum, minimum, count = expense_functions.expense_analysis()
        
        print(f"1, Total amount: {total}\n"
              f"2. Highest amount --{high_name}: {maximum}\n"
              f"3. Lowest amount --{low_name}: {minimum}\n"
              f"4. Number of expenses: {count}")
        
    
    
    elif option == 7:
        print(storage.save_expense(expense_functions.expenses))
        break
        
               
    