# todo.py

FILE_NAME = "tasks.txt"


def load_tasks():
    """Load tasks from the text file."""
    try:
        with open(FILE_NAME, "r") as file:
            tasks = [line.strip() for line in file.readlines()]
        return tasks
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    """Save tasks to the text file."""
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def view_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks available.\n")
    else:
        print("\n===== TO-DO LIST =====")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
        print()


def add_task(tasks):
    """Add a new task."""
    task = input("Enter new task: ").strip()

    if task:
        tasks.append(task)
        save_tasks(tasks)
        print("✅ Task added successfully!\n")
    else:
        print("Task cannot be empty.\n")


def remove_task(tasks):
    """Remove a task by number."""
    if not tasks:
        print("No tasks to remove.\n")
        return

    view_tasks(tasks)

    try:
        index = int(input("Enter task number to remove: "))

        if 1 <= index <= len(tasks):
            removed = tasks.pop(index - 1)
            save_tasks(tasks)
            print(f"🗑️ Removed: {removed}\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def main():
    tasks = load_tasks()

    while True:
        print("====== TO-DO LIST MENU ======")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Thank you for using To-Do List!")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()