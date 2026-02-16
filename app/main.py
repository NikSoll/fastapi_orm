from venv import create

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app import models, schmas,crud
from app.database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)
app = FastAPI(title="My proj", description="FastAPI ORM RestAPI")

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.post("/tasks", response_model=schmas.Task, status_code=status.HTTP_201_CREATED)
def create_task(task: schmas.TaskCreate, db: SessionLocal = Depends(get_db)):
    return crud.create_task(db=db, task=task)

@app.get("/tasks",response_model=List[schmas.Task])
def read_tasks(skip:int =0, limit:int = 100, db:Session = Depends(get_db)):
    tasks = crud.get_tasks(db, skip=skip, limit=limit)
    return tasks

@app.get("/tasks/{task_id}", response_model=schmas.Task)
def read_task(task_id:int, db:Session = Depends(get_db)):
    db_task = crud.get_task(db, task_id=task_id)
    if db_task is None:
        raise HTTPException
    return db_task

@app.put("/tasks/{task_id}", response_model=schmas.Task)
def update_task(task_id: int, task_update: schmas.TaskUpdate, db: Session = Depends(get_db)):
    db_task = crud.update_task(db, task_id=task_id, task_update=task_update)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task

@app.delete("/tasks/{task_id}", response_model=schmas.Task)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    db_task = crud.delete_task(db, task_id=task_id)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task