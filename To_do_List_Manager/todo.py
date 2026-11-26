tasks =[]
while True:
    print("1. Add task: ")
    print("2. View Tasks: ")
    print("3. Mark Done: ")
    print("4. Delete Task: ")
    print("5. Exit") 
    choice = input("Enter your choice: ")
# CREATE Task 
    if choice=="1":
        task_title =input("Enter task title: ")
        if task_title=="":
            print("Task can't be empty")
        else:
            task ={
            "title" :task_title,
            "done":False
            }
            tasks.append(task)
            print("Tasks added successfully!")
#  READ Task 
    elif choice=="2":
        if len(tasks)==0:
            print("No Tasks Yet!")
        else:
            num=1
            for i in tasks:
               if i["done"]==True:
                   print(num ,i["title"] ,"[x]")
               else:
                   print(num ,i["title"] ,"[ ]") 
               num +=1

#  UPDATE Task               
    elif choice=="3":
        print(tasks)
        if len(tasks)==0:
             print("No Tasks added yet!")
        else:
            user_number= int(input("choose a number from list: "))
            if user_number>=1 and user_number<=len(tasks):
            # seeked help from AI 
               tasks[user_number-1]["done"]=True
               print("Task marked as done")
            # mistake
            # i["done"]=True
            else:
               print("Invalid task number")

#DELETE Task
    elif choice=="4":
        print(tasks)
        if len(tasks)==0:
            print("No Tasks added yet!")
        else:
            user_number= int(input("choose a number from list: "))
            if user_number>=1 and user_number<=len(tasks):
                # seeked help from AI 
                tasks.pop(user_number-1)
                print("Task deleted successfully")
            else:
                print("Invalid task number")

# EXIT
    elif choice=="5":
        done_tasks=0
        pending_tasks=0
        for i in tasks:
            if i["done"]==True:
                done_tasks+=1
            else:
                pending_tasks+=1
        print(f"Done: {done_tasks}")
        print(f"Pending: {pending_tasks}")
        print("GOODBYE!!")
        break
    else:
        print("Invalid choice")
