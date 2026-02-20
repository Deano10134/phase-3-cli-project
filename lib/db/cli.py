import sys
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from tabulate import tabulate
from models import User, Project, Task

DATABASE_URL = "sqlite:///task_manager.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def list_users():
    session = Session()
    users = session.query(User).all()
    table = [[u.id, u.username, u.email] for u in users]
    print(tabulate(table, headers=["ID", "Username", "Email"]))
    session.close()

def list_projects():
    session = Session()
    projects = session.query(Project).all()
    table = [[p.id, p.name, p.owner.username] for p in projects]
    print(tabulate(table, headers=["ID", "Name", "Owner"]))
    session.close()

def list_tasks():
    session = Session()
    tasks = session.query(Task).all()
    table = [
        [
            t.id,
            t.title,
            t.status,
            t.assignee.username,
            "Yes" if t.is_overdue else "No"
        ]
        for t in tasks
    ]
    print(tabulate(table, headers=["ID", "Title", "Status", "Assignee", "Overdue"]))
    session.close()

def add_task():
    session = Session()
    title = input("Title: ")
    description = input("Description: ")
    priority = int(input("Priority (1-5): "))
    status = input("Status (TODO/IN_PROGRESS/DONE): ")
    project_id = int(input("Project ID: "))
    assignee_id = int(input("Assignee User ID: "))
    estimated_minutes = int(input("Estimated Minutes: "))
    estimated_hours = float(input("Estimated Hours: "))
    new_task = Task(
        title=title,
        description=description,
        priority=priority,
        status=status,
        project_id=project_id,
        assignee_id=assignee_id,
        estimated_minutes=estimated_minutes,
        estimated_hours=estimated_hours
    )
    session.add(new_task)
    session.commit()
    print(f"Task '{title}' added.")
    session.close()

def main():
    print("Task Manager CLI")
    print("1. List Users")
    print("2. List Projects")
    print("3. List Tasks")
    print("4. Add Task")
    print("0. Exit")
    choice = input("Choose an option: ")
    if choice == "1":
        list_users()
    elif choice == "2":
        list_projects()
    elif choice == "3":
        list_tasks()
    elif choice == "4":
        add_task()
    elif choice == "0":
        sys.exit()
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    while True:
        main()
