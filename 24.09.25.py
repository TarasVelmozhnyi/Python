# Тема: JSON. Частина 1
# Завдання 1
# Напишіть гру вгадати число: комп’ютер загадує число
# від 1 до 100. Користувач вводить свої відповіді на що
# отримує підказки більше\менше.
# Якщо число вгадане менш ніж за 5 спроб, то переміг
# користувач, інакше комп’ютер.
# Реалізуйте такий функціонал:
#  почати нову гру – користувач вводить числа до
# правильної відповіді
#  вивести результат – кількість перемог та програшів
#  зберегти дані – зберегти кількості перемог та
# програшів у файл
#  завантажити дані – завантажити кількості перемог
# та програшів
# Реалізуйте все функціями

import json
import random

FILE_NAME = "results.json"


def load_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
        print(" Дані завантажено.")
        return data
    except FileNotFoundError:
        print(" <UNK> <UNK> .")
        return {"wins": 0, "losses": 0}


def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    print("Дані є!")


def new_game(data):
    secret_number = random.randint(1, 100)
    attempts = 0

    print(" початок гри")
    print("Комп'ютер загадав число від 1 до 100.")

    while True:
        try:
            guess = int(input(" Введіть  число: "))
            attempts += 1

            if guess < secret_number:
                print(" Загадане число більше!")
            elif guess > secret_number:
                print(" Загадане число менше!")
            else:
                print(f" Ви вгадали число {secret_number} за {attempts} спроб!")
                if attempts < 5:
                    print(" Перемога користувача!")
                    data["wins"] += 1
                else:
                    print(" Цього разу переміг комп’ютер.")
                    data["losses"] += 1
                break

        except ValueError:
            print(" Введіть, число!")

    return data


def show_results(data):
    print(f"Перемог: {data['wins']}")
    print(f"Програшів: {data['losses']}")



def main():
    data = load_data()

    while True:
        print("меню")
        print("1. Почати нову гру")
        print("2. Показати результати")
        print("3. Зберегти дані")
        print("4. Завантажити дані")
        print("5. Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            data = new_game(data)
        elif choice == "2":
            show_results(data)
        elif choice == "3":
            save_data(data)
        elif choice == "4":
            data = load_data()
        elif choice == "5":
            print("пока")
            break
        else:
            print("Невірний вибір. Спробуй ще ")


if __name__ == "__main__":
    main()
