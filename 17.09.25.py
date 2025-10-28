
from queue import LifoQueue

class Task:
     def __init__(self,name):
         self.name = name
         self.subtasks = []


     def do(self):
         if self.subtasks:
             print("Task {} is done".format(self.name))
         else:
             print("Task {} is done".format(self.name))
         return self.subtasks



class Project:
    def __init__(self, name):
        self.name = name
        self.tasks = LifoQueue()
        initial_task = Task(name)
        self.tasks.put(initial_task)

    def do_task(self):
        if self.tasks.empty():
            print("Стек завдань порожній!")
            return

        current_task = self.tasks.get()
        subtasks = current_task.do()

        for subtask in reversed(subtasks):
            self.tasks.put(subtask)

    def is_finished(self):
        return self.tasks.empty()

