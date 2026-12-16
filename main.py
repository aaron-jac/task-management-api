
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from threading import Lock

app = FastAPI()

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = None
    completed: bool = False
class Task(TaskCreate):
    id: int
class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    completed: bool | None = None
    
task_lock = Lock()
tasks: dict[int, Task] = {}
next_id = 1

@app.get("/")
def root():
    return {"message": "Task Management API is running"}

@app.get("/tasks", response_model=list[Task])
def get_tasks(
    completed: bool | None = None,
    search: str | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100)
):
    result = list(tasks.values())

    if completed is not None:
        result = [
            task for task in result
            if task.completed == completed
        ]

    if search is not None:
        result = [
            task for task in result
            if search.lower() in task.title.lower()
        ]

    return result[skip:skip + limit]

@app.post("/tasks", status_code=201, response_model=Task)
def create_task(task: TaskCreate):
    global next_id

    with task_lock:
        new_task = Task(
            id=next_id,
            **task.model_dump()
        )

    tasks[next_id] = new_task
    next_id += 1

    return new_task

@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return tasks[task_id]

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskCreate):
    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    updated_task = Task(
        id=task_id,
        **task.model_dump()
    )

    tasks[task_id] = updated_task

    return updated_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    del tasks[task_id]

    return {"message": "Task deleted successfully"}

@app.patch("/tasks/{task_id}", response_model=Task)
def partial_update_task(task_id: int, task: TaskUpdate):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    update_data = task.model_dump(exclude_unset=True)

    for field in ("title", "completed"):
        if field in update_data and update_data[field] is None:
            raise HTTPException(
                status_code=422,
                detail=f"{field} cannot be null"
            )

    updated_task = tasks[task_id].model_copy(
        update=update_data
    )

    tasks[task_id] = updated_task

    return updated_task