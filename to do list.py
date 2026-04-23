import json

tasks = []

def load_tasks():
    global tasks
    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
    except:
        tasks = []

def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

def add_task():
    task = input("Enter task: ")
    tasks.append({"task": task, "done": False})

def view_tasks():
    for i, t in enumerate(tasks):
        status = "✔" if t["done"] else "✘"
        print(f"{i+1}. {t['task']} [{status}]")

def delete_task():
    view_tasks()
    num = int(input("Enter task number to delete: "))
    tasks.pop(num-1)

def mark_done():
    view_tasks()
    num = int(input("Enter task number to mark done: "))
    tasks[num-1]["done"] = True

load_tasks()

while True:
    print("\n1.Add 2.View 3.Delete 4.Mark Done 5.Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        mark_done()
    elif choice == "5":
        save_tasks()
        break
