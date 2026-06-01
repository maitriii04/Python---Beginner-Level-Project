import os

file_name = "ExpenseTrackerData.txt"

#Add Expense-----------------------------------------------------------
def AddExpense():
    Category = input("Add Category: ")
    Amount = input("Add Amount: ")
    
    with open("ExpenseTrackerData.txt", "a") as file:
        file.write(f"{Category},{Amount}\n")
        
    print("Expense Added!")

#View Expense----------------------------------------------------------
def ShowExpense():
    if not os.path.exists(file_name):
        print("No Expense Found!!!\n") 
        return  
        
    with open("ExpenseTrackerData.txt","r") as file:
        data = file.readlines()
    
    if(len(data) == 0):
        print("No Expense available\n")
        return
    
    print("\n--- Expense List ---")
    
    for expense in data:
        Category, Amount = expense.strip().split(",")
        print(f"Amount: ₹{Amount} | Category: {Category}")
      
    print()
    
    
#Total Spending---------------------------------------------------------
def TotalSpend():
    if not os.path.exists(file_name):
        print("No Expense Found!!!\n") 
        
    total = 0
    
    with open("ExpenseTrackerData.txt","r") as file:
        data = file.readlines()
        
    for expense in data:
        Category, Amount = expense.strip().split(",")
        total += float(Amount)
        
    print(f"\nTotal Monthly Spending: {total}\n")
    
#Main Menu
while True:
    print("--------Expense Tracker--------")
    print("1. Add Expense")
    print("2. Show Expense")
    print("3. Total Spending")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        AddExpense()
    elif choice == "2":
        ShowExpense()
    elif choice == "3":
         TotalSpend()
    elif choice == "4":
        print("Thank you")
        break
    else:
        print("Invalid choice!!")
         
    