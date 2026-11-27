from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Task API")


class TaskInput(BaseModel):
    title: str = Field(min_length=1, max_length=100, pattern=r"\S")
    priority: int = Field(ge=1, le=5, strict=True)


class Task(TaskInput):
    id: int


tasks: dict[int, Task] = {}


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(data: TaskInput) -> Task:
    task = Task(id=len(tasks) + 1, **data.model_dump())
    tasks[task.id] = task
    return task


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]
