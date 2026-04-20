import os
import json

class TodoList:
    def __init__(self, filename):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        else:
            return []

    def save_tasks(self):
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f)

    def add_task(self, task):
        self.tasks.append({'task': task, 'done': False})
        self.save_tasks()

    def delete_task(self, index):
        if index < len(self.tasks):
            del self.tasks[index]
            self.save_tasks()

    def mark_task_as_done(self, index):
        if index < len(self.tasks):
            self.tasks[index]['done'] = True
            self.save_tasks()

    def mark_task_as_undone(self, index):
        if index < len(self.tasks):
            self.tasks[index]['done'] = False
            self.save_tasks()

    def list_tasks(self):
        for i, task in enumerate(self.tasks):
            status = 'Done' if task['done'] else 'Undone'
            print(f"{i+1}. {task['task']} - {status}")

def main():
    todo = TodoList('todo.json')
    while True:
        print("1. Qo'shish")
        print("2. O'chirish")
        print("3. Qilgan")
        print("4. Qilmas")
        print("5. Ko'rish")
        print("6. Chiqish")
        choice = input("Izoh: ")
        if choice == '1':
            task = input("Qo'shish: ")
            todo.add_task(task)
        elif choice == '2':
            index = int(input("O'chirish: ")) - 1
            todo.delete_task(index)
        elif choice == '3':
            index = int(input("Qilgan: ")) - 1
            todo.mark_task_as_done(index)
        elif choice == '4':
            index = int(input("Qilmas: ")) - 1
            todo.mark_task_as_undone(index)
        elif choice == '5':
            todo.list_tasks()
        elif choice == '6':
            break
        else:
            print("Xato izoh")

if __name__ == "__main__":
    main()
```

Bu kodda biz CLI interfeysi yaratamiz, unda quyidagi amallar qilish mumkin:
- Qo'shish: yangi vazifa qo'shish
- O'chirish: vazifa o'chirish
- Qilgan: vazifa qilganligini tasdiqlash
- Qilmas: vazifa qilmasligini tasdiqlash
- Ko'rish: vazifalarni ro'yxatga ko'rish
- Chiqish: dasturni tugatish

Vazifalar JSON faylda saqlanadi.
