# Simple To-Do List Program

tasks = []

def show_menu():
    print("\n--- TO-DO LIST ---")
    print("1. View tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Mark task as done")
    print("5. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        if not tasks:
            print("No tasks yet!")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, 1):
                status = "✅ Done" if task["done"] else "❌ Not Done"
                print(f"{i}. {task['title']} - {status}")

    elif choice == '2':
        title = input("Enter task name: ")
        tasks.append({"title": title, "done": False})
        print("Task added!")

    elif choice == '3':
        num = int(input("Enter task number to remove: "))
        if 0 < num <= len(tasks):
            removed = tasks.pop(num - 1)
            print(f"Removed task: {removed['title']}")
        else:
            print("Invalid task number!")

    elif choice == '4':
        num = int(input("Enter task number to mark as done: "))
        if 0 < num <= len(tasks):
            tasks[num - 1]["done"] = True
            print(f"Marked '{tasks[num - 1]['title']}' as done!")
        else:
            print("Invalid task number!")

    elif choice == '5':
        print("Exiting... Have a productive day!")
        break

    else:
        print("Invalid choice! Please try again.")