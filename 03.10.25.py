# Завдання 1
# Створіть клас Pet з атрибутами
#  name – ім’я тварини
#  satiety – рівень ситості(від 0 до 100, за замовчуванням 50)
#  energy – рівень енергії (від 0 до 100, за замовчуванням 50)
# Методи:
#  sleep() – збільшує energy до 100
#  eat(food_amont) – їсть, збільшує satiety на food_amount
#  play(activity_level) – абстрактний метод
#  make_sound() – просто pass
# Створіть клас Cat
# Методи:
#  play(activity_level) – якщо satiety > 60, зменшує energy на
# 2*acticity_level та satiety на acticity_level
#  make_sound() – виводить ‘Мяу’
#  catch_mouse() – якщо energy > 30, ловить мишу. Якщо
# satiety > 40, то грається з мишею, інакше їсть
# Створіть клас Dog
# Методи:
#  play(activity_level) – якщо satiety > 15, зменшує energy на
# Домашнє завдання
# acticity_level//2 та satiety на acticity_level//2
#  make_sound() – виводить ‘Гав’
#  fetch_ball() – ловить м’яча якщо satiety>10, зменшує
# energy на 5



from abc import ABC, abstractmethod


class Person(ABC):
    def __init__(self, name,satiety=50,energy=50):
        self.name = name
        self.satiety = satiety
        self.energy = energy

    def sleep(self):
        self.energy -= 100
        print(f"виспався {self.name}")

    def eat(self):
        self.energy += 100
        print(f"<UNK> {self.name} eats {self.satiety}")

    @abstractmethod
    def play(self):
        pass

    def make_sound(self):
        print("<UNK>")
        pass


class Cat(Person):
    def play(self, activity_level):
        if self.satiety > 60:
            self.energy = max(0,self.energy - activity_level, self.energy)
            self.satiety = max(0,self.satiety - activity_level, self.satiety)
            print(f"game {self.name} їжа {self.satiety},енергія {self.energy}")
        else:
            print(f"game {self.name} голодний для гри {self.satiety}")

    def make_sound(self):
        print("<UNK>")

    def catch_mouse(self):
        if self.energy > 30:
            if self.satiety > 40:
                print(f"game {self.name} граеться з мишею")
            else:
                print(f"game {self.name} <UNK> зловив і з'їв мишку")
                self.eat(10)
        else:
            print(f"game {self.name} <UNK> втомився ловити мишей")


class Dog(Person):
    def play(self, activity_level):
        if self.satiety > 60:
            self.energy = max(0,self.energy - activity_level, self.energy)
            self.satiety = max(0,self.satiety - activity_level, self.satiety)
            print(f"game {self.name} паграли ,не голодний {self.satiety},енергія {self.energy}")
        else:
            print(f"game {self.name} голодний шоб грати")

    def make_sound(self):
        print("<UNK>")

    def fetch_ball(self):
        if self.satiety > 10:
            self.energy = max(0, self.energy - 5)
            print(f" {self.name} приніс м'яча "
                  f" {self.energy} енергія")
        else:
            print(f"game {self.name} голодий грати")



if __name__ == "__main__":
    print("кіт")
    cat = Cat("кицька",satiety=50,energy=50)
    cat.make_sound()
    cat.catch_mouse()
    cat.make_sound()
    cat.eat()
    cat.sleep()

    print("пес")
    dog = Dog("барбос",satiety=50,energy=50)
    dog.make_sound()
    dog.fetch_ball()
    dog.sleep()
    dog.play(10)
    dog.eat()

