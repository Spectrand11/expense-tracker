import expense_functions
import json
def save_expense(expenses):
    expenses = expense_functions.expenses
    for expense in expenses:
        expense["date"] = str(expense["date"])
    with open("expense_tracker/saved_expenses.json","w") as file:
        json.dump(expenses,file,indent =4)
        return f"Expenses saved successfully!!"
        
def load_expense():
    try:
        with open("expense_tracker/saved_expenses.json","r") as file:
            all_expenses = json.load(file)
            expenses = []
            for expense in all_expenses:
                expenses.append(expense)
        
            return expenses
    except json.JSONDecodeError:
        return None
       
         
            