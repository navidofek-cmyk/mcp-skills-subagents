"""
Simple in-memory Todo REST API built with FastAPI.
Used as the demo target for /code-review, /generate-tests, /explain-code, /refactor skills.
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uuid

app = FastAPI(title="Todo API", version="1.0.0")

# In-memory store: {id: task_dict}
_tasks: dict[str, dict] = {}


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    done: bool = False


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    done: Optional[bool] = None


@app.get("/tasks")
def list_tasks():
    return list(_tasks.values())


@app.post("/tasks", status_code=201)
def create_task(body: TaskCreate):
    task_id = str(uuid.uuid4())
    task = {"id": task_id, **body.model_dump()}
    _tasks[task_id] = task
    return task


@app.get("/tasks/{task_id}")
def get_task(task_id: str):
    if task_id not in _tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return _tasks[task_id]


@app.patch("/tasks/{task_id}")
def update_task(task_id: str, body: TaskUpdate):
    if task_id not in _tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    updates = {k: v for k, v in body.model_dump().items() if v is not None}
    _tasks[task_id].update(updates)
    return _tasks[task_id]


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: str):
    if task_id not in _tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del _tasks[task_id]


def get_stats():
    total = len(_tasks)
    done = sum(1 for t in _tasks.values() if t["done"])
    return {"total": total, "done": done, "pending": total - done}


@app.get("/stats")
def stats():
    return get_stats()
