
# 1. Напишіть програму, яка приймає два цілих числа від
# користувача і виводить суму діапазону чисел між ними.\

a = int(input("Введіть перше число: "))
b = int(input("Введть друге число: "))

start = min(a, b)
end = max(a, b)

total = sum(range(start, end + 1))
print(f" <UNK>: {total}")


# 2. Напишіть програму, для знаходження суми всіх парних
# чисел від 1 до 100.

total = 0
for i in range(1, 101):
    if i % 2 == 0:
        total = total + i

print(f" сума парних чисел: {total}")


# 3. Напишіть програму, яка приймає рядок від користувача і
# виводить кожну літеру рядка на окремому рядку.

text = input("Введіть рядок: ")

for litera in text:
    print(litera)


# 4. Напишіть програму, яка створює список цілих чисел та
# виводить новий список, який містить лише парні числа з
# вихідного списку.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = []

for n in numbers:
    if n % 2 == 0:
        even.append(n)

print(f" : {even}")



# 5. Напишіть функцію, яка приймає список рядків від
# користувача і повертає новий список, що містить лише
# рядки, що починаються з великої літери.

def choose_large(lines):
    result = []
    for l in lines:
        if l and lines.isupper():
            result.append(l)
    return result

enter = input("введіть рядки ")

list_lines = [x.strip() for x in enter.splitlines(",")]

new_list = choose_large(list_lines)
print(f" рядки що з великою літери: {new_list}")



# 6. Напишіть функцію, яка приймає список рядків від
# користувача і повертає новий список, що містить лише
# рядки, які містять слово "Python".

def choose_python(lines):
    result = []
    for l in lines:
        if "python" in l:
            result.append(l)
    return result

enter = input("введіть рядки через кому ")
list_lines = [x.strip() for x in enter.splitlines(",")]
new_list = choose_python(list_lines)
print(f" рядки що містятть 'Python': {new_list}")



# 7. (додаткове на кристалики)Напишіть програму, яка
# створює словник, де ключами є слова, а значеннями - їхні
# визначення. Дозвольте користувачу додавати, видаляти
# та шукати слова у цьому словнику.

slovnyk = {}

while True:
    print("1 - додай слово")
    print("2 - видалити слово")
    print("3 - знайти слово")
    print("4 - показати всі слова")
    print("5 - вийти")
    vibor = input("Вибери дію: ")

    if vibor == "1":
        slovo = input("Введи слово: ")
        znach = input("Введи його значення: ")
        slovnyk[slovo] = znach

    elif vibor == "2":
        slovo = input("Яке слово видалити? ")
        if slovo in slovnyk:
            del slovnyk[slovo]
        else:
            print("Такого слова нема.")

    elif vibor == "3":
        slovo = input("Яке слово шукаєш? ")
        if slovo in slovnyk:
            print(slovnyk[slovo])
        else:
            print("Такого слова нема.")

    elif vibor == "4":
        print(slovnyk)

    elif vibor == "5":
        break

    else:
        print("Невірний вибір.")



# Частина 2: Об'єктно-орієнтоване програмування (ООП)
# Симулятор роботи сайту
# WebSite: Основний клас, який представляє вебсайт.
# Атрибути: назва сайту, URL, список сторінок.
# Методи: додавання/видалення сторінок, відображення
# інформації про сайт.
# WebPage: Клас, який представляє окрему сторінку на сайті.
# Атрибути: заголовок сторінки, вміст, дата публікації.
# Методи: відображення деталей сторінки.
# Реалізація функціональності:
# Дозвольте користувачеві створювати новий сайт з
# певною назвою та URL. Додайте можливість створювати нові
# сторінки для сайту, вводячи заголовок та вміст. Реалізуйте
# функцію для видалення сторінок з сайту. Включіть функцію
# для відображення всієї інформації про сайт, включаючи
# список усіх сторінок.
# Розробіть простий текстовий інтерфейс для взаємодії з
# користувачем. Користувач повинен мати змогу вибирати дії,
# такі як створення сайту, додавання/видалення сторінок,
# перегляд інформації про сайт.


from datetime import datetime


class WebPage:

    def __init__(self, title, content):
        self.title = title
        self.content = content
        self.publication_date = datetime.now()

    def display_details(self):
        print(" {self.title}")
        print(f"Вміст: {self.content}")
        print(f"Дата публікації: {self.publication_date.strftime('"сьогодні"')}")
        print("-" * 40)


class WebSite:

    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.pages = []

    def add_page(self, title, content):
        new_page = WebPage(title, content)
        self.pages.append(new_page)
        print(f"Сторінку '{title}'  додано до сайту!")

    def remove_page(self, title):
        for page in self.pages:
            if page.title.lower() == title.lower():
                self.pages.remove(page)
                print(f"Сторінку '{title}'  видаляємо <UNK> !")
                return
        print(f"Сторінку з  '{title}' не знайшли.")


    def display_info(self):
        print(f" Сайт: {self.name}")
        print(f"URL: {self.url}")
        print(f"Кількість сторінок: {len(self.pages)}")
        if self.pages:
            print("Список сторінок:")
            for page in self.pages:
                print(f" {page.title}")
        else:
            print("На сайті поки немає сторінок.")



def main():
    website = None

    while True:
        print("/n menu")
        print("1. Створити новий сайт")
        print("2. Додати сторінку")
        print("3. Видалити сторінку")
        print("4. Переглянути інформацію про сайт")
        print("0. Вийти")
        choice = input("Оберіть дію: ")

        if choice == "1":
            name = input("Введіть назву сайту: ")
            url = input("Введіть URL сайту: ")
            website = WebSite(name, url)
            print(f"Створено сайт {name} ({url})")

        elif choice == "2":
            if website:
                title = input("Назва сторінки: ")
                content = input("Вміст сторінки: ")
                page = WebPage(title, content)
                website.add_page(page)
            else:
                print("️ Спершу створіть сайт!")

        elif choice == "3":
            if website:
                title = input("Введіть назву сторінки для видалення: ")
                website.remove_page(title)
            else:
                print(" Сайт ще не створено!")

        elif choice == "4":
            if website:
                website.display_info()
            else:
                print(" Спершу створіть сайт!")

        elif choice == "0":
            print(" До побачення!")
            break

        else:
            print(" Невірно  вибрали, спробуйте ще разок.")

main()





