tasks=[]
while True:
    print("\nTo-Do List")
    print("1.Add Task")
    print("2.Show Tasks")
    print("3.Delete Task")
    print("4.Exit")
    choice = input("Choose an Option: ")
    if choice=="1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added")
    elif choice=="2":
        if len(tasks)==0:
            print("No tasks available")
        else:
            for i in range(len(tasks)):
                print(i+1,tasks[i])
    elif choice=="3":
        if len(tasks)==0:
            print("No tasks to delete")
        else:
            for i in range(len(tasks)):
                print(i+1,tasks[i])
            num=int(input("Enter task number to delete:"))
            tasks.pop(num-1)
            print("Task deleted")
    elif choice=="4":
        print("Thank you")
        break
    else:
        print("Invalid choice")