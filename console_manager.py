import json

MENU_ACTION = ["Добавить задачу",
               "Показать задачи",
               "Удалить задачу",
               "Сохранить задачи",
               "Загрузить задачи",
               "Выйти"]

TASK_PRIORITY = ["низкий", "средний", "высокий"]

TODO_LIST = []


def display_lists(listing):  # функция для просмотра списков
    for index, key in enumerate(listing, start=1):
        print(f"> {index}) {key}")


def view_current_lists(tasks):  # функция для просмотра текущих задач
    for index, key in enumerate(tasks, start=1):
        print(f"{index}. {key['title']} [{key['priority']}] ")


def continue_button():  # функция ожидания действия от пользователя
    input("Введите любую клавишу для продолжения: ")


while True:
    display_lists(MENU_ACTION)

    try:  # защита от строк
        ACTION = int(input("Выберете действие цифрой: "))

        if ACTION < 1 or ACTION > 6:
            print("Такого действия не существует! ")
            continue_button()
            continue

    except ValueError:
        print("Введите число!")
        continue_button()
        continue

    if ACTION == 6:  # сразу прописываю выход из программы, дабы избежать всевозможных багов
        print("Вы вышли из программы!")
        break

    elif ACTION == 1:  # добавить задачу

        TASK_TITLE = input("Создайте задачу: ")

        display_lists(TASK_PRIORITY)  # просмотр списка приоритета

        while True:
            try:
                SPECIFY_PRIORITY = int(input("Укажите приоритет задачи цифрой: "))

                if SPECIFY_PRIORITY < 1:
                    print("Такого действия не существует! ")
                    display_lists(TASK_PRIORITY)
                    continue

                SPECIFY_PRIORITY = TASK_PRIORITY[SPECIFY_PRIORITY - 1]
                break

            except ValueError:
                print("Введите число!")
                display_lists(TASK_PRIORITY)
                continue

            except IndexError:
                print("Такого действия не существует! ")
                display_lists(TASK_PRIORITY)
                continue

        NEW_TASK = {  # записываем введённые пользователем данные в переменной
            "title": TASK_TITLE,
            "priority": SPECIFY_PRIORITY
        }
        TODO_LIST.append(NEW_TASK)  # с этой переменной передаем в словарь все выведенные данные
        print("Задача добавлена!")
        continue_button()


    elif ACTION == 2:  # просмотр задач через enumerate
        if not TODO_LIST:
            print("Список задач пуст!")
            continue_button()
        else:
            print("Ваши задачи: ")
            view_current_lists(TODO_LIST)
            continue_button()

    elif ACTION == 3:
        if not TODO_LIST:
            print("Чтобы удалить задачу, нужно её добавить!!!")

        else:  # не забыть сделать локальный цикл
            print("Ваши задачи: ")
            view_current_lists(TODO_LIST)
            while True:
                try:
                    delete_task = int(input("Удалите интересующую задачу по списку: "))

                    if delete_task == 0:
                        print("Вы отменили удаление задачи!")
                        break

                    elif delete_task < 1:
                        print("Такого действия не существует! ")
                        continue

                    TODO_LIST.pop(delete_task - 1)
                    print("Задача удалена!")
                    break

                except ValueError:
                    print("Введите цифрой!")
                    view_current_lists(TODO_LIST)

                except IndexError:
                    print("Такой задачи нет! ")
                    view_current_lists(TODO_LIST)

    elif ACTION == 4:
        with open("Tasks/file_tasks.json", "w", encoding="utf-8") as file:
            json.dump(TODO_LIST, file, ensure_ascii=False, indent=3)
            print("Задача сохранена!")
            continue_button()

    elif ACTION == 5:
        with open("Tasks/file_tasks.json", "r", encoding="utf-8") as file:
            text = json.load(file)
            if text:

                for index, key in enumerate(text, start=1):
                    print(f"{index}) Задача: {key['title']}\nПриоритет: {key['priority']} ")
                continue_button()

            else:
                print("Задачи не загружены!")
                continue_button()
