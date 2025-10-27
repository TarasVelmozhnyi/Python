
# Завдання 1
# Посилання на код
# Використовуючи чергу створіть клас FastFoodQueue для
# організації роботи черг у фасфуді. Є 4 каси, новий клієнт стає
# в ту, де найменше людей. Коли клієнт зробив замовлення,
# його добавляють в чергу на отримання. Має зберігатися час,
# коли людина зробила замовлення, та коли отримала
# замовлення. Інформація про час обслуговування має
# зберігатись у окремому списку
# Атрибути:
#  queues – список з 4-ма чергами до кас
#  order_queue – черга клієнтів на отримання замовлення
#  service_duration_history – список з часом обслуговування
# клієнтів
# Методи:
#  add(client) – додає клієнта в найкоротшу чергу
#  serve(idx) – обслуговуємо клієнта з черги за індексом.
# Треба додати клієнта в order_queue разом з часом коли
# зроблено замовлення
#  make_order() – видає готове замовлення клієнту та
# обраховує скільки часу очікував клієнт. Це число треба
# добавити в service_duration_history
# Практичне завдання
#  show_statistics() – виводить мінімальний, максимальний
# та середній час обслуговування клієнтів
from queue import Queue
import time


class Client:
    def __init__(self,name):
        self.name = name
        self.order_time = None
        self.receive_time = None


class FastFoodQueue:
    def __init__(self):
        self.queues = [Queue(), Queue(),Queue(),Queue()] #  queues – список з 4-ма чергами до кас
        self.order_queue = Queue()  #  order_queue – черга клієнтів на отримання замовлення
        self.service_duration_history = []  #  service_duration_history – список з часом обслуговування


    def add(self, client):
        #  add(client) – додає клієнта в найкоротшу чергу
        shortest = min(self.queues, key=lambda q: q.qsize())
        shortest.put(client)


    def serve(self, idx):
        #  serve(idx) – обслуговуємо клієнта з черги за індексом.
        if self.queues[idx].empty():
            print(f"Черга {idx + 1} порожня")
            return
        client = self.queues[idx].get()
        order_time = time.time()
        self.order_queue.put((client, order_time))
        print(f"{client} зробив замовлення на касі {idx + 1}")

    def make_order(self):
        """#  make_order() – видає готове замовлення клієнту та
        # обраховує скільки часу очікував клієнт. Це число треба
        # добавити в service_duration_history"""
        if self.order_queue.empty():
            print("Немає  замовлень")
            return

        client, order_time = self.order_queue.get()
        receive_time = time.time()
        duration = receive_time - order_time
        self.service_duration_history.append(duration)

    def show_statistics(self):
        """#  show_statistics() – виводить мінімальний, максимальний
           # та середній час обслуговування клієнтів"""
        if not self.service_duration_history:
            print("Немає даних для статистики.")
            return




# Завдання 2

from queue import  PriorityQueue

class Passenger:
    def __init__(self, name, priority, baggage):
        self.name = name
        self.priority = priority
        self.baggage = baggage


class Zone:
    def __init__(self, name):
        self.name = name
        self.passengers = PriorityQueue()

    def add(self, passenger):
        self.passengers.put(passenger.priority, passenger)


    def serve_passenger(self):
        if self.passengers.empty():
            return None
        passenger = self.passengers.get()
        return passenger


class RegistrationZone(Zone):
    def __init__(self, name):
        super().__init__(name)

    def serve_passenger(self):
        if self.passengers.empty():
            return None

        priority,passenger = self.passengers.get()

        if "ticket" in passenger.baggage:
            print(f"{passenger.name} add ticket")
            return passenger, True
        else:
            print(f"{passenger.name} not ticket")
            return passenger, False



class SecurityZone(Zone):
    def __init__(self, name, priority, baggage):
        super().__init__(name)


    def serve_passenger(self):
        if self.passengers.empty():
            return None

        priority, passenger = self.passengers.get()
        dangerous_items = {"ніж", "зброя", "вибухівка"}
        baggage_items = set(passenger.baggage)

        if baggage_items & dangerous_items:
            print(f"{passenger.name} not safety , {baggage_items & dangerous_items}")
            return passenger, False
        else:
            print(f"{passenger.name} safety")
            return passenger, True



class BoardingZone(Zone):
    def __init__(self, name):
        super().__init__(name)

    def serve_passenger(self):
        if self.passengers.empty():
            return None

        priority, passenger = self.passengers.get()
        print(f"Посадка {passenger.name} ")
        return passenger, True

class Airport:
    def __init__(self, name):
        self.name = name
        self.zones = {
            'реєстрація': RegistrationZone('реєстрація'),
            'безпека': SecurityZone('безпека'),
            'посадка': BoardingZone('посадка')
        }
        self.passengers = []

    def add(self, passenger):
        self.zones['реєстрація'].add(passenger)

    def serve_registration(self):
        result = self.zones['реєстрація'].serve_passenger()
        if result:
            passenger, success = result
            if success:
                self.zones['безпека'].add(passenger)
            else:
                print(f"{passenger.name} ннема реєстрації")


    def serve_security_control(self):
        result = self.zones['безпека'].serve_passenger()
        if result:
            passenger, success = result
            if success:
                self.zones['посадка'].add(passenger)
            else:
                print(f"{passenger.name}не є безпечним")

    def serve_boarding(self):
        result = self.zones['посадка'].serve_passenger()
        if result:
            passenger, success = result
            if success:
                self.passengers.append(passenger)



airoport = Airport('<UNK>')

p1 = Passenger("Іван", 1, ["білет", "книга", "ноутбук"]),
p2 = Passenger("Марія", 2, ["білет", "ніж", "косметика"]),
p3 = Passenger("Петро", 1, ["білет", "телефон", "зарядка"]),
p4 = Passenger("Олена", 3, ["книга", "їжа"]),  # not bilet

airoport.add(p1)
airoport.add(p2)
airoport.add(p3)
airoport.add(p4)

