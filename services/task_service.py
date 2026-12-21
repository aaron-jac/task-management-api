from sqlalchemy.orm import Session
from schemas import TaskCreate, TaskUpdate
from repositories import task_repository


def get_tasks(db: Session, completed, search, skip, limit):
    return task_repository.get_tasks(
        db, completed, search, skip, limit
    )


def get_task(db: Session, task_id: int):
    return task_repository.get_task(db, task_id)


def create_task(db: Session, task: TaskCreate):
    return task_repository.create_task(
        db,
        task.title,
        task.description,
        task.completed
    )


def update_task(db: Session, task_id: int, task: TaskCreate):
    existing_task = task_repository.get_task(db, task_id)

    if existing_task is None:
        return None

    existing_task.title = task.title
    existing_task.description = task.description
    existing_task.completed = task.completed

    return task_repository.save_task(db, existing_task)


class InvalidTaskUpdateError(ValueError):
    pass


def patch_task(db: Session, task_id: int, task: TaskUpdate):
    existing_task = task_repository.get_task(db, task_id)

    if existing_task is None:
        return None

    update_data = task.model_dump(exclude_unset=True)

    for field in ("title", "completed"):
        if field in update_data and update_data[field] is None:
            raise InvalidTaskUpdateError(f"{field} cannot be null")

    for field, value in update_data.items():
        setattr(existing_task, field, value)

    return task_repository.save_task(db, existing_task)


def delete_task(db: Session, task_id: int):
    task = task_repository.get_task(db, task_id)

    if task is None:
        return False

    task_repository.delete_task(db, task)

    return True