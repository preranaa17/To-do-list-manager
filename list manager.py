# Simple To-Do List Program
# Tasks are saved in file so they don't delete after closing

import json

FILENAME = "my_tasks.json"

# read tasks from file
def read_tasks():
    try:
        with open(FILENAME, "r") as f:
            return json.load(f)
    except:
        return []

# write tasks to file
def write_tasks(data):
    with open(FILENAME, "w") as f:
        json.dump(data, f, indent=3)

# add task
def add_task():
    tasks = read_tasks()
    name = input("Enter task: ")
    task = {"task": name, "status": "Pending"}
    tasks.append(task)
    write_tasks(tasks)
    print("Task added 😊")

# show all tasks
def show_tasks():
    tasks = read_tasks()
    if not tasks:
        print("No tasks yet!")
        return

    print("\n--- Tasks ---")
    for i, t in enumerate(tasks, start=1):
        print(f"{i}) {t['task']}  --> [{t['status']}]")

# mark complete
def complete_task():
    tasks = read_tasks()
    show_tasks()
    if not tasks:
        return

    try:
        n = int(input("\nWhich task completed? : "))
        tasks[n-1]["status"] = "Done"
        write_tasks(tasks)
        print("Great! Task marked Done ✔")
    except:
        print("Invalid input!")

# delete task
def delete_task():
    tasks = read_tasks()
    show_tasks()
    if not tasks:
        return

    try:
        n = int(input("\nEnter task no to delete: "))
        tasks.pop(n-1)
        write_tasks(tasks)
        print("Task deleted ❌")
    except:
        print("Invalid choice!")

# main menu
def main():
    while True:
        print("\n====== TO DO MANAGER ======")
        print("1 Add Task")
        print("2 View Tasks")
        print("3 Mark Task Done")
        print("4 Delete Task")
        print("5 Exit")

        ch = input("Choice: ")

        if ch == "1":
            add_task()
        elif ch == "2":
            show_tasks()
        elif ch == "3":
            complete_task()
        elif ch == "4":
            delete_task()
        elif ch == "5":
            print("Thanks for using 😊")
            break
        else:
            print("Wrong choice!")

main()
