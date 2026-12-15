import json

FILE = "tasks.json"
tasks = []


def load_tasks():
    global tasks
    try:
        with open(FILE, "r") as f:
            tasks = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        tasks = []


def save_tasks():
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def view_tasks():
    if not tasks:
        print("No Tasks Available!")
    for i, t in enumerate(tasks, 1):
        print(f"\n{i}. {t['name']}")
        print("Description:", t["description"])
        print("Status:", t["status"])


def get_task():
    view_tasks()
    if not tasks:
        return None
    try:
        i = int(input("Enter Task ID: ")) - 1
        return i if 0 <= i < len(tasks) else None
    except ValueError:
        print("Invalid ID!")
        return None


def add_task():
    name = input("Task Name: ").strip()
    desc = input("Description: ").strip()

    if name:
        tasks.append({"name": name, "description": desc, "status": "Pending"})
        save_tasks()
        print("Task Added!")
    else:
        print("Name Required!")


def update_task():
    i = get_task()
    if i is None:
        print("Task Not Found!")
        return

    print("1. Update Details\n2. Update Status")
    choice = input("Choice: ")

    if choice == "1":
        name = input("New Name: ").strip()
        desc = input("New Description: ").strip()
        tasks[i]["name"] = name or tasks[i]["name"]
        tasks[i]["description"] = desc or tasks[i]["description"]

    elif choice == "2":
        status = input("1. Pending / 2. Completed: ").strip().lower()
        if status in ["1", "pending"]:
            tasks[i]["status"] = "Pending"
        elif status in ["2", "completed"]:
            tasks[i]["status"] = "Completed"
        else:
            print("Invalid Status!")
            return
    else:
        print("Invalid Choice!")
        return

    save_tasks()
    print("Task Updated!")


def delete_task():
    i = get_task()
    if i is not None:
        tasks.pop(i)
        save_tasks()
        print("Task Deleted!")
    elif tasks:
        print("Task Not Found!")


def search_task():
    name = input("Search Task: ").strip().lower()
    found = False

    for i, t in enumerate(tasks, 1):
        if name and name in t["name"].lower():
            print(f"\n{i}. {t['name']} - {t['status']}")
            found = True

    if not found:
        print("Task Not Found!")


load_tasks()

while True:
    print("\n===== TODO APP =====")
    print("1. Add Task\n2. View Tasks\n3. Update Task")
    print("4. Delete Task\n5. Search Task\n6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        search_task()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")