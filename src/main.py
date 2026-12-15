def add_task(tasks, title):
    tasks.append(title)
    print("Задача добавлена")


def show_tasks(tasks):
    if not tasks:
        print("Список задач пуст")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")


def delete_task(tasks, number):
    if 0 <= number < len(tasks):
        tasks.pop(number)
        print("Задача удалена")


def main():
    tasks = []

    while True:
        print("\n1. Добавить задачу")
        print("2. Показать задачи")
        print("3. Удалить задачу")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            title = input("Введите задачу: ")
            add_task(tasks, title)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            number = int(input("Номер задачи: ")) - 1
            delete_task(tasks, number)
        elif choice == "0":
            break


if __name__ == "__main__":
    main()