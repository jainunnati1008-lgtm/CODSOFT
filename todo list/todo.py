# To-Do List Application in Python

tasks = []

def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

def view_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task():
    task = input("Enter the task: ")
    tasks.append(task)
    print("✅ Task added successfully!")

def update_task():
    view_tasks()
    if len(tasks) > 0:
        task_no = int(input("\nEnter task number to update: "))
        if 0 < task_no <= len(tasks):
            new_task = input("Enter the new task: ")
            tasks[task_no-1] = new_task
            print("✅ Task updated successfully!")
        else:
            print("❌ Invalid task number.")

def delete_task():
    view_tasks()
    if len(tasks) > 0:
        task_no = int(input("\nEnter task number to delete: "))
        if 0 < task_no <= len(tasks):
            removed = tasks.pop(task_no-1)
            print(f"🗑️ Task '{removed}' deleted successfully!")
        else:
            print("❌ Invalid task number.")

while True:
    show_menu()
    choice = input("Choose an option (1-5): ")

    if choice == '1':
        view_tasks()
    elif choice == '2':
        add_task()
    elif choice == '3':
        update_task()
    elif choice == '4':
        delete_task()
    elif choice == '5':
        print("👋 Exiting... Goodbye!")
        break
    else:
        print("❌ Invalid choice. Please try again.")