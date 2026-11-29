id = 1
while True:
    print(">>>>>>EXPENSE TRACKER<<<<<<")
    print(">>>>>>TRACK YOUR DAILY EXPENSES USING THIS PROGRAM<<<<<<<")
    print(f"1. Add an expense\n"
          f"2. View all expenses\n"
          f"3. Search for an expense\n"
          f"4. Update an existing expense\n"
          f"5. Delete an expense\n"
          f"6. Exit")
    try:
        option = int(input("Select an option from the menu(1-6): "))
        if option < 1 or option > 6:
            print("Enter a valid option from menu(1-6!!)")
            continue
    except ValueError:
         print("Enter a valid option from menu(1-6!!)")
         continue