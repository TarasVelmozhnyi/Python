# Завдання 1
# Створіть клас Passenger з атрибутами
#  name – ім’я
#  destination – місце, куди прямує
# Завдання 2
# Створіть клас Transport з атрибутами
#  speed – швидкість
# Методи
#  move(destination, distance) – рухається до місця
# призначення, виводить інформацію як довго їхали
# Завдання 3
# Створіть клас Bus з атрибутами
#  passengers – список пасажирів(об’єкти класу Passenger)
#  capacity – максимальна можлива кількість пасажирів
# Методи
#  board_passenger(passenger) – якщо є місце, додає
# пасажира
#  move(destination, distance) – висаджує всіх пасажирів, які
# хочуть вийти в даному місці(виводить їхню загальну
# кількість) та викликає батьківський метод move()
import sqlite3


# Завдання 1
class Passenger:
    def __init__(self, name, destination):
        self.name = name
        self.destination = destination


# Завдання 2
class Transport:
    def __init__(self, speed):
        self.speed = speed

    def move(self, destination, distance):
        time = distance / self.speed  # час у годинах
        print(f" рухається  {destination}. Відстань: {distance} км. час дороги: {time} год.")


# Завдання 3
class Bus(Transport):
    def __init__(self, speed, capacity):
        super().__init__(speed)
        self.capacity = capacity
        self.passengers = []

    def board_passenger(self, passenger):
        if len(self.passengers) < self.capacity:
            self.passengers.append(passenger)
            print(f"Пасажир {passenger.name} сів у автобус.")
        else:
            print(f"Автобус повний! Пасажир {passenger.name} не може сісти.")

    def move(self, destination, distance):

        leaving = [p for p in self.passengers if p.destination == destination]
        self.passengers = [p for p in self.passengers if p.destination != destination]

        print(f"Висаджено {len(leaving)} пасажирів у {destination}.")
        if leaving:
            print("Вийшли:", ", ".join(p.name for p in leaving))
        else:
            print("Ніхто не вийшов на цій зупинці.")
        print()

        super().move(destination, distance)


bus = Bus(speed=80, capacity=2)

bus.board_passenger(Passenger("Іван", "Київ"))
bus.board_passenger(Passenger("Марія", "Львів"))
bus.board_passenger(Passenger("Олег", "Харків"))

bus.move("Львів", 540)

bus.move("Київ", 540)


