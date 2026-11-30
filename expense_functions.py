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
     