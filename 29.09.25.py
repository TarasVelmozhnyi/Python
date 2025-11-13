# Модуль 13. Пакування даних
# Тема: Pickle. Частина 2
# Завдання 1
# Напишіть програму для збереження даних про музичні
# групи у вигляді словника, де ключ – назва групи, значення –
# список альбомів.
# Напишіть функціонал:
#  додати новий гурт
#  додати новий альбом
#  зберегти дані через json
#  зберегти дані через pickle
#  завантажити дані через json
#  завантажити дані через pickle


import json
import pickle

JSON_FILE = "bands.json"
PICKLE_FILE = "bands.pkl"


def add_band(data):

    name = input(" Введіть назву гурту: ")
    if name in data:
        print(" цей гурт  існує.")
    else:
        data[name] = []
        print(f" Гурт '{name}' додано.")
    return data


def add_album(data):

    name = input("Введіть назву гурту: ")
    if name not in data:
        print(" Цього гурту ще немає. Спочатку додайте його.")
    else:
        album = input(" Введіть назву альбому: ")
        data[name].append(album)
        print(f" Альбом '{album}' додано до гурту '{name}'.")
    return data


def save_json(data):
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    print(" Дані збережено у JSON.")


def save_pickle(data):
    with open(PICKLE_FILE, "wb") as file:
        pickle.dump(data, file)
    print(" Дані збережено у Pickle.")


def load_json():
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        print("завантажено з JSON.")
    except FileNotFoundError:
        print("JSON файл не знайдено.")
        data = {}
    return data


def load_pickle():
    try:
        with open(PICKLE_FILE, "rb") as file:
            data = pickle.load(file)
        print(" завантажено з Pickle.")
    except FileNotFoundError:
        print("Pickle файл не знайдено. Створюємо новий ")
        data = {}
    return data


def show_bands(data):
    if not data:
        print(" Список порожній.")
    else:
        print(" Музичні гурти та альбоми:")
        for band, albums in data.items():
            print(f" {band}: {', '.join(albums) if albums else 'немає альбомів'}")


def main():
    data = {}

    while True:
        print("/т  МЕНЮ ")
        print("1. Додати гурт")
        print("2. Додати альбом")
        print("3. Показати всі гурти")
        print("4. Зберегти у JSON")
        print("5. Зберегти у Pickle")
        print("6. Завантажити з JSON")
        print("7. Завантажити з Pickle")
        print("8. Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            data = add_band(data)
        elif choice == "2":
            data = add_album(data)
        elif choice == "3":
            show_bands(data)
        elif choice == "4":
            save_json(data)
        elif choice == "5":
            save_pickle(data)
        elif choice == "6":
            data = load_json()
        elif choice == "7":
            data = load_pickle()
        elif choice == "8":
            print(" !")
            break
        else:
            print(" Невірний вибір. Спробуй ще раз.")


if __name__ == "__main__":
    main()
