from sqlalchemy.orm import Session
from app.models import Project, User
from app.schemas import ProjectCreate, ProjectUpdate
from app.database import get_db
from app.config import settings
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import HTTPException, status


def get_projects_by_user(db: Session, user_id: str):
    return db.query(Project).filter(Project.user_id == user_id).all()


def get_project_by_id(db: Session, project_id: str, user_id: str):
    return db.query(Project).filter(Project.id == project_id, Project.user_id == user_id).first()


def create_project(db: Session, project: ProjectCreate, user_id: str):
    db_project = Project(name=project.name, description=project.description, user_id=user_id)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project


def update_project(db: Session, project_id: str, project_update: ProjectUpdate, user_id: str):
    db_project = get_project_by_id(db, project_id, user_id)
    if not db_project:
        return None

    if project_update.name is not None:
        db_project.name = project_update.name
    if project_update.description is not None:
        db_project.description = project_update.description

    db.commit()
    db.refresh(db_project)
    return db_project


def delete_project(db: Session, project_id: str, user_id: str):
    db_project = get_project_by_id(db, project_id, user_id)
    if not db_project:
        return False

    db.delete(db_project)
    db.commit()
    return True