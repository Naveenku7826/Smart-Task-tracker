from task_manager import add_task, list_tasks, complete_task, delete_task

def print_menu():
    print("\nSmart Task Tracker")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

def main():
    while True:
        print_menu()
        choice = input("Choose an option: ")
        if choice == '1':
            desc = input("Enter task description: ")
            add_task(desc)
            print("Task added.")
        elif choice == '2':
            tasks = list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                for i, t in enumerate(tasks):
                    status = "✓" if t['completed'] else "✗"
                    print(f"{i+1}. [{status}] {t['description']}")
        elif choice == '3':
            idx = int(input("Enter task number to complete: ")) - 1
            if complete_task(idx):
                print("Task marked as completed.")
            else:
                print("Invalid task number.")
        elif choice == '4':
            idx = int(input("Enter task number to delete: ")) - 1
            if delete_task(idx):
                print("Task deleted.")
            else:
                print("Invalid task number.")
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
