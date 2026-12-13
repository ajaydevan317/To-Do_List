tasks = []

def add_task():
    name = input("Enter task name: ")
    description = input("Enter description: ")

    tasks.append({
        "name": name,
        "description": description,
        "status": "Pending"
    })

    print("Task added!")


def view_tasks():
    if not tasks:
        print("No tasks available")
        return

    for i, task in enumerate(tasks, 1):
        print(f"\n{i}. {task['name']}")
        print("Description:", task["description"])
        print("Status:", task["status"])


def update_status():
    view_tasks()

    if not tasks:
        return

    task_id = int(input("Enter task ID: "))

    if 1 <= task_id <= len(tasks):
        print("1. Pending")
        print("2. Completed")

        choice = input("Select status: ")

        if choice == "1":
            tasks[task_id - 1]["status"] = "Pending"
        elif choice == "2":
            tasks[task_id - 1]["status"] = "Completed"
        else:
            print("Invalid choice")
            return

        print("Status updated!")
    else:
        print("Invalid task ID")


def delete_task():
    view_tasks()

    if not tasks:
        return

    task_id = int(input("Enter task ID: "))

    if 1 <= task_id <= len(tasks):
        tasks.pop(task_id - 1)
        print("Task deleted!")
    else:
        print("Invalid task ID")


while True:

    print("\n===== TODO APP =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Status")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_status()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice")