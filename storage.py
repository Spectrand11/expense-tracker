import expense_functions
import json
from pathlib import Path


FILE = Path(__file__).with_name("saved_expenses.json")
def save_expense(expenses):
    expenses = expense_functions.expenses
    for expense in expenses:
        expense["date"] = str(expense["date"])
    with open(FILE,"w") as file:
        json.dump(expenses,file,indent =4)
        return f"Expenses saved successfully!!"
        
def load_expense():
    try:
        with open(FILE,"r") as file:
            all_expenses = json.load(file)
            expenses = []
            for expense in all_expenses:
                expenses.append(expense)
        
            return expenses
    except json.JSONDecodeError:
        return None
    except FileNotFoundError:
        return None
    except TypeError:
        return None
         
            