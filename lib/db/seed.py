from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, Project, Task, TimeLog  # Import your models
from datetime import datetime, timedelta

# Database setup
DATABASE_URL = "sqlite:///task_manager.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

# Create the tables
Base.metadata.create_all(engine)

# Seed Users
users = [
    User(username="alice", email="alice@example.com", password="password"),
    User(username="bob", email="bob@example.com", password="password"),
]

session.add_all(users)
session.commit()

# Seed Projects
projects = [
    Project(name="Website Redesign", description="Update the company website", owner_id=users[0].id),
    Project(name="App Launch", description="Launch the new mobile app", owner_id=users[1].id),
]

session.add_all(projects)
session.commit()

# Seed Tasks
tasks = [
    Task(
        title="Design homepage",
        description="Create a new homepage design",
        priority=1,
        status="TODO",
        due_date=datetime.now() + timedelta(days=7),
        estimated_minutes=180,
        project_id=projects[0].id,
        assignee_id=users[0].id,
    ),
    Task(
        title="Write launch blog post",
        description="Draft the announcement blog post",
        priority=2,
        status="IN_PROGRESS",
        due_date=datetime.now() + timedelta(days=3),
        estimated_minutes=120,
        project_id=projects[1].id,
        assignee_id=users[1].id,
    ),
]

session.add_all(tasks)
session.commit()

# Seed TimeLogs
time_logs = [
    TimeLog(
        task_id=tasks[0].id,
        start_time=datetime.now() - timedelta(hours=2),
        end_time=datetime.now() - timedelta(hours=1),
        duration_minutes=60,
    ),
    TimeLog(
        task_id=tasks[1].id,
        start_time=datetime.now() - timedelta(hours=1),
        end_time=datetime.now(),
        duration_minutes=60,
    ),
]

session.add_all(time_logs)
session.commit()

session.close()
print("Seeded the database with task manager data.")
