# Завдання 1
# Використовуючи класи з практичної реалізуйте клас Shop з
# трьома чергами до кас. Кожна черга реалізується через
# двозв’язний список
# Атрибути
#  queue1, queue2, queue3 – черги до кас
# Методи
#  add_buyer(name, idx) – додає покупця в кінець черги
# номер idx
#  serve_buyer(idx) – обслуговує покупця з черги
# idx(вивести повідомлення та видалити покупця з черги)
# Якщо черга стала порожньою, то викликати _reorder(idx)
#  _reorder(idx) – з усіх черг останній покупець переходить
# в чергу з номером idx
#  display_info() – виводить на екран 3 черги



class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def is_empty(self):
        return self.head is None

    def append(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    def pop_front(self):
        if self.is_empty():
            return None
        data = self.head.data
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        else:
            self.tail = None
        return data

    def pop_back(self):
        if self.is_empty():
            return None
        data = self.tail.data
        self.tail = self.tail.prev
        if self.tail:
            self.tail.next = None
        else:
            self.head = None
        return data

    def display(self):
        items = []
        current = self.head
        while current:
            items.append(current.data)
            current = current.next
        return items


class Shop:
    def __init__(self):
        self.queue1 = DoublyLinkedList()
        self.queue2 = DoublyLinkedList()
        self.queue3 = DoublyLinkedList()

    def _get_queue(self, idx):
        if idx == 1:
            return self.queue1
        elif idx == 2:
            return self.queue2
        elif idx == 3:
            return self.queue3
        else:
            raise ValueError(" черга має бути 1, 2 або 3.")

    def add_buyer(self, name, idx):
        queue = self._get_queue(idx)
        queue.append(name)
        print(f"Покупець {name} став у чергу {idx}")

    def serve_buyer(self, idx):
        queue = self._get_queue(idx)
        if queue.is_empty():
            print(f"черга {idx} порожня.")
            return

        buyer = queue.pop_front()
        print(f"Покупця {buyer} з черги №{idx} обслуговуванно.")

        if queue.is_empty():
            self._reorder(idx)

    def _reorder(self, idx):
        print(f"Черга №{idx} порожня. Перерозподіл покупців...")

        for i in [1, 2, 3]:
            if i == idx:
                continue
            queue = self._get_queue(i)
            if not queue.is_empty():
                last_buyer = queue.pop_back()
                self._get_queue(idx).append(last_buyer)
                print(f"Покупець {last_buyer} перейшов із черги №{i} до черги {idx}")
                return

        print("Усі черги порожні.")

    def display_info(self):
        print(f"Черга 1: {self.queue1.display()}")
        print(f"Черга 2: {self.queue2.display()}")
        print(f"Черга 3: {self.queue3.display()}")






















