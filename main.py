def main():
    task = input("Enter a todo item: ")

    with open("todos.txt", "a") as file:
        file.write(task + "\n")

    print("Todo saved!")


if __name__ == "__main__":
    main()
