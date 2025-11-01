
                      # 🚗 Car 🚗 #

# Модуль 12. Структури даних
# Тема: Дерева. Частина 4
# Завдання 1
# Використовуючи бінарні дерева, організуйте роботу
# автопарку, де зберігаються автомобілі, відсортовані за
# маркою
# Клас Car
# Атрибути:
#  brand – модель автомобіля
#  model – марка автомобіля
#  year – рік випуску
# Клас CarPark
# Атрибути:
#  cars – дерево з автомобілями
# Методи:
#  add(car) – добавити автомобіль
#  remove(model) – видалити автомобіль
#  search(model) – пошук автомобіля за маркою, якщо є
# то повертає книгу інакше None
#  __len__() – кількість автомобілів
#  sell_car(client, model) – продати автомобіль клієнту,
# якщо така марка присутня



class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def __str__(self):
        return f"{self.brand} {self.model} ({self.year})"


class Node:
    def __init__(self, car):
        self.car = car
        self.left = None
        self.right = None


class CarPark:
    def __init__(self):
        self.root = None
        self.count = 0

    def add(self, car):
        if not self.root:
            self.root = Node(car)
        else:
            self._add_recursive(self.root, car)
        self.count += 1


    def search(self, model):
        return self._search_recursive(self.root, model)


    def remove(self, model):
        self.root, deleted = self._remove_recursive(self.root, model)
        if deleted:
            self.count -= 1
        return deleted


    def __len__(self):
        return self.count

    def sell_car(self, client, model):
        car = self.search(model)
        if car:
            self.remove(model)
            print(f" {client} купив автомобіль {car}")
            return car
        else:
            print(f" Автомобіль моделі {model} не знайдено.")
            return None



park = CarPark()
park.add(Car("Toyota", "Corolla", 2020))
park.add(Car("Vittori", "Vittori", 2020))
park.add(Car("Phoenix", "Phoenix", 2020))


print("шукаємо:")
print(park.search("Civic"))

print("продажа:")
park.sell_car("Олена", "Civic")

print(f" автомобілів у парку: {len(park)}")
