# ---- real scenario: Task Manager ----

class Task:
    def __init__(self, title, priority=1):
        self.title = title
        self.priority = priority
        self.completed = False

    def __str__(self):
        status = "done" if self.completed else "pending"
        return f"[{status}] {self.title} (priority {self.priority})"


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, title, priority=1):
        self.tasks.append(Task(title, priority))

    def remove_task(self, title):
        self.tasks = [t for t in self.tasks if t.title != title]

    def complete_task(self, title):
        for t in self.tasks:
            if t.title == title:
                t.completed = True

    def prioritize(self):
        self.tasks.sort(key=lambda t: t.priority, reverse=True)

    def show_pending(self):
        for t in self.tasks:
            if not t.completed:
                print(t)

    def show_completed(self):
        for t in self.tasks:
            if t.completed:
                print(t)


tm = TaskManager()
tm.add_task("finish assignment", 3)
tm.add_task("join class", 1)
tm.add_task("eat food", 2)

tm.complete_task("finish assignment")
tm.prioritize()

print("Pending:")
tm.show_pending()

print("Completed:")
tm.show_completed()