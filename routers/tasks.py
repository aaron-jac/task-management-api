from fastapi import APIRouter, HTTPException, Query
from schemas import Task, TaskCreate, TaskUpdate
from services import task_service
from dependencies import DbSession

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.get("", response_model=list[Task])
def get_tasks(
    db: DbSession,
    completed: bool | None = None,
    search: str | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100)
):
    return task_service.get_tasks(
        db, completed, search, skip, limit
    )


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int, db: DbSession):
    task = task_service.get_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.post("", status_code=201, response_model=Task)
def create_task(
    task: TaskCreate,
    db: DbSession
):
    return task_service.create_task(db, task)


@router.put("/{task_id}", response_model=Task)
def update_task(
    task_id: int,
    task: TaskCreate,
    db: DbSession
):
    updated_task = task_service.update_task(db, task_id, task)

    if updated_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return updated_task


@router.patch("/{task_id}", response_model=Task)
def patch_task(
    task_id: int,
    task: TaskUpdate,
    db: DbSession
):
    try:
        updated_task = task_service.patch_task(db, task_id, task)

    except task_service.InvalidTaskUpdateError as e:
        raise HTTPException(
            status_code=422,
            detail=str(e)
        )

    if updated_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return updated_task


@router.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    db: DbSession
):
    deleted = task_service.delete_task(db, task_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )