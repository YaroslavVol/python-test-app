from sqlalchemy.orm import Session

from app.models.task import Task
from app.schemas.task import *

def get_tasks(db: Session, task_status: Status):
    if task_status is not None:
        return db.query(Task).filter(Task.status == task_status).all()
    else:
        return db.query(Task).all()

def get_task(db: Session, task_id: int):
    return db.query(Task).filter(Task.id == task_id).first()

def create_task(db: Session, task: TaskCreate):
    task = Task(
        title=task.title,
        description=task.description,
        status=Status.NEW,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    return task

def update_task(db: Session, task_update: TaskUpdate, task_id: int):
    task = get_task(db, task_id)
    if task is not None:
        task.title = task_update.title if task_update.title is not None else task.title
        task.description = task_update.description if task_update.description is not None else task.description
        task.status = task_update.status if task_update.status is not None else task.status
        task.updated_at = datetime.now()
        db.commit()
        db.refresh(task)
        return task
    else:
        return None

def delete_task(db: Session, task_id: int):
    return db.query(Task).filter(Task.id == task_id).delete()

