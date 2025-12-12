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

    choice = input("Choose an option (1 or 2): ")

    if choice == "1":
        add_todo()
    elif choice == "2":
        list_todos()
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
def main():
    task = input("Enter a todo item: ")

    with open("todos.txt", "a") as file:
        file.write(task + "\n")

    print("Todo saved!")


if __name__ == "__main__":
    main()
