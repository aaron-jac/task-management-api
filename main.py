
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = None
    completed: bool = False
class Task(TaskCreate):
    id: int

tasks: dict[int, Task] = {}
next_id = 1

@app.get("/")
def root():
    return {"message": "Task Management API is running"}

@app.get("/tasks")
def get_tasks():
    return list(tasks.values())

@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    global next_id

    new_task = Task(
        id=next_id,
        **task.model_dump()
    )

    tasks[next_id] = new_task
    next_id += 1

    return new_task

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return tasks[task_id]

@app.put("/tasks/{task_id}")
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