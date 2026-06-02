
file_name = "ToDoListData.txt"

#Add Task-------------------------------------------
def AddTask():
    Task = input("Enter your task: ")
    
    with open(file_name,"a") as file:
        file.write(Task + "\n")
        
    print("Task Added!!!")
   
#View Task-------------------------------------------- 
def ViewTask():
    with open(file_name) as file:
        data = file.readlines()
        
        if(len(data)==0):
            print("No task!!")
            return
        
        for num,task in enumerate(data,start=1):
          #  Task = task.strip()
            print(f"{num}. {task.strip()}")
            
        print()

#Delete task------------------------------------------
def DelTask():
    with open(file_name,"a") as file:
        data = file.readlines()
        
        
        
while True:
    print("1. Add Task ")
    print("2. Show Task ")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        AddTask()
    elif choice == "2":
        ViewTask()
    else:    
        print("Invalid choice!!!")
    