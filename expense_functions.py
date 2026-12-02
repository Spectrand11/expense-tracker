expenses = []

def add_expense(name,amount,date,id,description,category):
    expense = {}
    expense["id"] = id
    expense["name"] = name
    expense["amount"] = amount
    expense["description"] = description
    expense["category"] = category
    expense["date"] = date 
    expenses.append(expense)
    return f"Expense added successfully!!"    

def view_expenses():
    return expenses

def search_expense(word):
    all_expense = []
    for expense in expenses:
        sentence = expense["name"] + " "+ expense["category"]+" "+expense["description"]
        if word in sentence:
            all_expense.append(expense)
    return all_expense

def find_expense(id):
    for expense in expenses:
        if expense["id"] == id:
            return expense
        
def update_field(id,field,new_entry):
    for expense in expenses:
        if expense["id"] == id:
            expense[field] = new_entry
            return f"Changed successfully!!"
    
def delete_expense(id):
    for expense in expenses:
        if expense["id"] == id:
            expenses.remove(expense)
            return f"Deleted successfully!!"
    return f"An expense with that id was not found!!, view all expenses and try again"

def expense_analysis():
    if expenses == []:
        return 0,0,0,0,0,0
    count = 0
    total = 0
    highest = expenses[0]["amount"]
    lowest = expenses[0]["amount"]
    high = ""
    low = ""
    
    for expense in expenses:
        count += 1
        total += expense["amount"]
    
    for expense in expenses:
        if expense["amount"] > highest:
            highest = expense["amount"]
            
        
    for expense in expenses:
          if expense["amount"] < lowest:
                lowest = expense["amount"]
    
    for expense in expenses:
        if expense["amount"] == highest:
            high = expense["name"]
        if expense["amount"] == lowest:
            low = expense["name"]
    return high, low, total, highest, lowest, count