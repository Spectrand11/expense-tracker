import json
from pathlib import Path


FILE = Path(__file__).with_name("saved_expenses.json")
def save_expense(expenses):
    with open(FILE,"w") as file:
        json.dump(expenses,file,indent =4)
        return f"Expenses saved successfully!!"
        
def load_expense():
    try:
        with open(FILE,"r") as file:
            all_expenses = json.load(file)
            return all_expenses
    except json.JSONDecodeError:
        return None
    except FileNotFoundError:
        return []
    except TypeError:
        return None
         
            