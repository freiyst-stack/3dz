from datetime import datetime

class Task:
    def __init__(self, title, description, deadline):
        self.title = title
        self.description = description
        self.deadline = deadline
        self.completed = False
    
    def mark_as_completed(self):
        self.completed = True
    
    def mark_as_pending(self):
        self.completed = False
    
    def days_until_deadline(self):
        deadline_date = datetime.strptime(self.deadline, '%Y-%m-%d')
        current_date = datetime.now()
        days_left = (deadline_date - current_date).days
        return days_left
    
    def is_overdue(self):
        return self.days_until_deadline() < 0 and not self.completed
    
    def __str__(self):
        status = "✅ Виконано" if self.completed else "❌ Не виконано"
        days_left = self.days_until_deadline()
        
        if self.is_overdue():
            deadline_info = f"❗ ПРОСТРОЧЕНО ({abs(days_left)} дн. тому)"
        elif days_left == 0:
            deadline_info = "⏰ СЬОГОДНІ!"
        elif days_left == 1:
            deadline_info = "⚠️ ЗАВТРА!"
        else:
            deadline_info = f"⏳ Залишилось днів: {days_left}"
        
        return (f"📋 {self.title}\n"
                f"   Опис: {self.description}\n"
                f"   Дедлайн: {self.deadline} ({deadline_info})\n"
                f"   Статус: {status}\n")

class TaskManager:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, title, description, deadline):
        task = Task(title, description, deadline)
        self.tasks.append(task)
        print(f"✅ Завдання '{title}' додано успішно!")
    
    def remove_task(self, title):
        for task in self.tasks:
            if task.title.lower() == title.lower():
                self.tasks.remove(task)
                print(f"✅ Завдання '{title}' видалено успішно!")
                return
        print(f"❌ Завдання '{title}' не знайдено!")
    
    def mark_task_completed(self, title):
        for task in self.tasks:
            if task.title.lower() == title.lower():
                task.mark_as_completed()
                print(f"✅ Завдання '{title}' позначено як виконане!")
                return
        print(f"❌ Завдання '{title}' не знайдено!")
    
    def mark_task_pending(self, title):
        for task in self.tasks:
            if task.title.lower() == title.lower():
                task.mark_as_pending()
                print(f"✅ Завдання '{title}' позначено як не виконане!")
                return
        print(f"❌ Завдання '{title}' не знайдено!")
    
    def show_all_tasks(self):
        if not self.tasks:
            print("📭 Список завдань порожній!")
            return
        
        print("\n" + "="*50)
        print("📋 ВСІ ЗАВДАННЯ:")
        print("="*50)
        
        for i, task in enumerate(self.tasks, 1):
            print(f"{i}. {task}")
    
    def show_completed_tasks(self):
        completed_tasks = [task for task in self.tasks if task.completed]
        
        if not completed_tasks:
            print("📭 Немає виконаних завдань!")
            return
        
        print("\n" + "="*50)
        print("✅ ВИКОНАНІ ЗАВДАННЯ:")
        print("="*50)
        
        for i, task in enumerate(completed_tasks, 1):
            print(f"{i}. {task}")
    
    def show_pending_tasks(self):
        pending_tasks = [task for task in self.tasks if not task.completed]
        
        if not pending_tasks:
            print("🎉 Всі завдання виконані!")
            return
        
        print("\n" + "="*50)
        print("❌ НЕВИКОНАНІ ЗАВДАННЯ:")
        print("="*50)
        
        for i, task in enumerate(pending_tasks, 1):
            print(f"{i}. {task}")
    
    def show_overdue_tasks(self):
        overdue_tasks = [task for task in self.tasks if task.is_overdue()]
        
        if not overdue_tasks:
            print("✅ Немає прострочених завдань!")
            return
        
        print("\n" + "="*50)
        print("❗ ПРОСТРОЧЕНІ ЗАВДАННЯ:")
        print("="*50)
        
        for i, task in enumerate(overdue_tasks, 1):
            print(f"{i}. {task}")
    
    def find_task(self, keyword):
        found_tasks = []
        keyword_lower = keyword.lower()
        
        for task in self.tasks:
            if (keyword_lower in task.title.lower() or 
                keyword_lower in task.description.lower()):
                found_tasks.append(task)
        
        if not found_tasks:
            print(f"🔍 Завдання з ключовим словом '{keyword}' не знайдено!")
            return
        
        print(f"\n🔍 РЕЗУЛЬТАТИ ПОШУКУ ЗА '{keyword}':")
        print("="*50)
        
        for i, task in enumerate(found_tasks, 1):
            print(f"{i}. {task}")

def main():
    manager = TaskManager()
    
    manager.add_task("Зробити домашнє завдання", 
                    "Виконати вправу з програмування на Python", 
                    "2024-01-20")
    
    manager.add_task("Купити продукти", 
                    "Молоко, хліб, яйця, фрукти", 
                    "2024-01-18")
    
    manager.add_task("Підготувати презентацію", 
                    "Створити слайди для зустрічі", 
                    "2024-01-25")
    
    manager.show_all_tasks()
    
    manager.mark_task_completed("Купити продукти")
    
    manager.show_completed_tasks()
    manager.show_pending_tasks()
    
    manager.find_task("домашнє")
    
    manager.remove_task("Підготувати презентацію")
    
    manager.show_all_tasks()

if __name__ == "__main__":
    main()
