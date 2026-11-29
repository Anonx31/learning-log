# To-do list with persistent storage in tasks.txt.

def load_tasks(filename="tasks.txt"):
    """Load tasks from file. Returns empty list if file missing."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return [line.rstrip("\n") for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(tasks, filename="tasks.txt"):
    """Save the task list to file, one task per line."""
    with open(filename, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


def show_tasks(tasks):
    """Display numbered task list or a friendly empty message."""
    if not tasks:
        print("\n📭 No tasks yet.\n")
        return
    print()
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    print()


def main():
    tasks = load_tasks()
    print(f"Loaded {len(tasks)} task(s) from tasks.txt.")

    while True:
        print("\n--- TO-DO MENU ---")
        print("1. Add task")
        print("2. View tasks")
        print("3. Remove task")
        print("4. Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            task = input("Enter task: ").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
                print("✅ Task saved.")
            else:
                print("⚠️ Empty task — not saved.")

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            if not tasks:
                print("📭 No tasks to remove.")
                continue
            show_tasks(tasks)
            try:
                idx = int(input("Enter task number to remove: "))
                if 1 <= idx <= len(tasks):
                    removed = tasks.pop(idx - 1)
                    save_tasks(tasks)
                    print(f"🗑️ Removed: {removed}")
                else:
                    print("⚠️ Invalid task number.")
            except ValueError:
                print("⚠️ Please enter a valid number.")

        elif choice == "4":
            save_tasks(tasks)
            print("💾 Tasks saved. Goodbye!")
            break

        else:
            print("⚠️ Invalid option. Try again.")


if __name__ == "__main__":
    main()