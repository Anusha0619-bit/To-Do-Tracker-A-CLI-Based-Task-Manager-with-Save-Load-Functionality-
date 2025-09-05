import json

class Task:
    def __init__(self, title, completed=False):
        self.title = title
        self.completed = completed

    def to_dict(self):
        return {'title': self.title, 'completed': self.completed}

    @staticmethod
    def from_dict(data):
        return Task(data['title'], data['completed'])

class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        self.tasks.append(Task(title))
        print(f"✅ Task added: {title}")

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = True
            print(f"✅ Task completed: {self.tasks[index].title}")
        else:
            print("❌ Invalid task number.")

    def list_tasks(self, show_all=True):
        print("\n📋 Task List:")
        for i, task in enumerate(self.tasks):
            if show_all or not task.completed:
                status = "✅" if task.completed else "❌"
                print(f"{i}. {task.title} [{status}]")
        print()

    def save_tasks(self, filename="tasks.txt"):
        with open(filename, 'w') as file:
            json.dump([task.to_dict() for task in self.tasks], file)
        print("💾 Tasks saved.")

    def load_tasks(self, filename="tasks.txt"):
        try:
            with open(filename, 'r') as file:
                data = json.load(file)
                self.tasks = [Task.from_dict(d) for d in data]
            print("📂 Tasks loaded.")
        except FileNotFoundError:
            print("⚠️ No saved task file found. Starting fresh.")

def main():
    manager = TaskManager()
    manager.load_tasks()

    while True:
        print("\n=== TO-DO TRACKER MENU ===")
        print("1. Add Task")
        print("2. Complete Task")
        print("3. List All Tasks")
        print("4. List Pending Tasks")
        print("5. Save Tasks")
        print("6. Load Tasks")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Enter task title: ")
            manager.add_task(title)
        elif choice == '2':
            manager.list_tasks()
            try:
                index = int(input("Enter task number to complete: "))
                manager.complete_task(index)
            except ValueError:
                print("❌ Please enter a valid number.")
        elif choice == '3':
            manager.list_tasks(show_all=True)
        elif choice == '4':
            manager.list_tasks(show_all=False)
        elif choice == '5':
            manager.save_tasks()
        elif choice == '6':
            manager.load_tasks()
        elif choice == '0':
            manager.save_tasks()
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
