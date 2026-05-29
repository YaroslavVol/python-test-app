from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.enums.status import Status
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from app.services import crud_task

router = APIRouter()

@router.get("", response_model=list[TaskResponse])
def get_tasks(task_status: Optional[Status] = Query(None), db: Session = Depends(get_db)):
    return crud_task.get_tasks(db, task_status)

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = crud_task.get_task(db, task_id)
    if task is not None:
        return task
    else:
        raise HTTPException(status_code=404, detail="Task is not found")

@router.post("/", response_model=TaskResponse, status_code=201, responses={400: {"description": "Incorrect data"}})
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return crud_task.create_task(db, task)

@router.patch("/{task_id}", response_model=TaskResponse, responses={400: {"description": "Incorrect data"}})
def patch_task(task_id: int, update_task: TaskUpdate, db: Session = Depends(get_db)):
    task = crud_task.get_task(db, task_id)
    if task is not None:
        crud_task.update_task(db, update_task, task_id)
        db.commit()
        db.refresh(task)

        return task
    else:
        return HTTPException(status_code=404, detail="Task is not found")

@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = crud_task.get_task(db, task_id)
    if task is not None:
        db.delete(task)
        db.commit()
        return None
    else:
        return HTTPException(status_code=404, detail="Task is not found")