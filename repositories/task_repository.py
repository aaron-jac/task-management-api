from sqlalchemy.orm import Session
from sqlalchemy import select
from models import TaskModel


def get_tasks(db: Session, completed, search, skip, limit):
    stmt = select(TaskModel)

    if completed is not None:
        stmt = stmt.where(TaskModel.completed == completed)

    if search:
        stmt = stmt.where(TaskModel.title.ilike(f"%{search}%"))

    stmt = stmt.order_by(TaskModel.id).offset(skip).limit(limit)

    return db.scalars(stmt).all()


def get_task(db: Session, task_id: int):
    return db.get(TaskModel, task_id)


def create_task(db: Session, title, description, completed):
    new_task = TaskModel(
        title=title,
        description=description,
        completed=completed
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


def save_task(db: Session, task: TaskModel):
    db.commit()
    db.refresh(task)

    return task


def delete_task(db: Session, task: TaskModel):
    db.delete(task)
    db.commit()