def add_todo():
    task = input("Enter a todo item: ")

    with open("todos.txt", "a") as file:
        file.write(task + "\n")

    print("Todo saved!")


def list_todos():
    try:
        with open("todos.txt", "r") as file:
            todos = file.readlines()
    except FileNotFoundError:
        todos = []

    if not todos:
        print("Your todo list is empty.")
        return

    print("Your todo list:")
    for i, task in enumerate(todos, start=1):
        print(f"{i}. {task.strip()}")

def main():
    print("1. Add todo")
    print("2. List todos")
    print("3. Delete todo")

    choice = input("Choose an option (1 / 2 / 3): ")

    if choice == "1":
        add_todo()
    elif choice == "2":
        list_todos()
    elif choice == "3":
        delete_todo()
    else:
        print("Invalid choice.")

def delete_todo():
    try:
        with open("todos.txt", "r") as file:
            todos = file.readlines()
    except FileNotFoundError:
        print("No todo file found.")
        return

    if not todos:
        print("Your todo list is empty.")
        return

    print("Your todo list:")
    for i, task in enumerate(todos, start=1):
        print(f"{i}. {task.strip()}")

    choice = input("Enter the number to delete: ")

    if not choice.isdigit():
        print("Invalid input.")
        return

    index = int(choice) - 1

    if index < 0 or index >= len(todos):
        print("Invalid number.")
        return

    deleted = todos.pop(index)

    with open("todos.txt", "w") as file:
        file.writelines(todos)

    print(f"Deleted: {deleted.strip()}")

if __name__ == "__main__":
    main()

