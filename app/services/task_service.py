from sqlalchemy.orm import Session
from app.models import Task, Project, User
from app.schemas import TaskCreate, TaskUpdate, TaskResponse
from app.database import get_db
from fastapi import HTTPException, status
from datetime import datetime
from typing import Optional, List


def get_tasks_by_user(db: Session, user_id: str, project_id: Optional[str] = None, status: Optional[str] = None) -> List[Task]:
    query = db.query(Task).filter(Task.user_id == user_id)
    
    if project_id:
        query = query.filter(Task.project_id == project_id)
    
    if status:
        query = query.filter(Task.status == status)
    
    return query.all()


def get_task_by_id(db: Session, task_id: str, user_id: str) -> Optional[Task]:
    return db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()


def create_task(db: Session, task: TaskCreate, user_id: str) -> Task:
    # Verify project ownership
    project = db.query(Project).filter(Project.id == task.project_id, Project.user_id == user_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found or not owned by user")
    
    db_task = Task(
        title=task.title,
        description=task.description,
        status=task.status,
        due_date=task.due_date,
        project_id=task.project_id,
        user_id=user_id
    )
    
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def update_task(db: Session, task_id: str, task_update: TaskUpdate, user_id: str) -> Optional[Task]:
    db_task = get_task_by_id(db, task_id, user_id)
    if not db_task:
        return None

    if task_update.title is not None:
        db_task.title = task_update.title
    if task_update.description is not None:
        db_task.description = task_update.description
    if task_update.status is not None:
        db_task.status = task_update.status
    if task_update.due_date is not None:
        db_task.due_date = task_update.due_date
    if task_update.project_id is not None:
        # Verify new project ownership
        project = db.query(Project).filter(Project.id == task_update.project_id, Project.user_id == user_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found or not owned by user")
        db_task.project_id = task_update.project_id

    db.commit()
    db.refresh(db_task)
    return db_task


def delete_task(db: Session, task_id: str, user_id: str) -> bool:
    db_task = get_task_by_id(db, task_id, user_id)
    if not db_task:
        return False

    db.delete(db_task)
    db.commit()
    return True