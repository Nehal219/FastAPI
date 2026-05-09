from src.tasks.dtos import TaskSchema
from src.tasks.models import TaskModel
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from src.user.models import UserModel



def create_task(body:TaskSchema, db:Session, user:UserModel):
    data = body.model_dump()
    new_task = TaskModel(title = data["title"],
                         desc = data["desc"],
                         is_completed = data["is_completed"],
                         user_id = user.id)
    
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


def get_all_tasks(db:Session, user:UserModel):
    tasks = db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    return tasks

def get_one_task(task_id:int, db:Session, user:UserModel):
    one_task = db.get(TaskModel, task_id)

    if not one_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found")
    
    if one_task.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are NOT AUTHORIZED to view this task")
    
    return one_task


def update_task(task_id:int, body:TaskSchema, db:Session, user:UserModel):
    one_task = db.get(TaskModel, task_id)

    if not one_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found")
    
    if one_task.user_id != user.id:
        raise HTTPException(401, detail="You are not allowed to update this task")
    
    data = body.model_dump()
    for field, value in data.items():
        setattr(one_task, field, value)

    db.commit()
    db.refresh(one_task)

    return one_task


def delete_task(task_id:int, db:Session, user:UserModel):
    one_task = db.get(TaskModel, task_id)

    if not one_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found")
    
    if one_task.user_id != user.id:
        raise HTTPException(401, detail="You are not allowed to delete this task")
    
    db.delete(one_task)
    db.commit()

    return None