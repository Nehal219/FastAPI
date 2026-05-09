from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from src.tasks.dtos import TaskResponseSchema, TaskSchema
from src.utils.db import get_db
from src.tasks import controller
from src.utils.helpers import is_auth
from src.user.models import UserModel

task_routes = APIRouter(prefix='/task')


@task_routes.post('/create', response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def create_task(body:TaskSchema, db:Session = Depends(get_db), user:UserModel = Depends(is_auth)):
    return controller.create_task(body, db, user)


@task_routes.get('/get_all_tasks', response_model=List[TaskResponseSchema], status_code=status.HTTP_200_OK)
def get_all_tasks(db:Session = Depends(get_db), user:UserModel = Depends(is_auth)):
    return controller.get_all_tasks(db, user)

@task_routes.get('/get_one_task/{task_id}', response_model=TaskResponseSchema, status_code=status.HTTP_200_OK)
def get_one_task(task_id:int, db:Session = Depends(get_db), user:UserModel = Depends(is_auth)):
    return controller.get_one_task(task_id, db, user)


@task_routes.put('/update/{task_id}', response_model=TaskResponseSchema, status_code=status.HTTP_201_CREATED)
def update_task(task_id:int, body:TaskSchema, db:Session = Depends(get_db), user:UserModel = Depends(is_auth)):
    return controller.update_task(task_id, body, db, user)


@task_routes.delete('/delete/{task_id}', response_model=None, status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int, db:Session = Depends(get_db), user:UserModel = Depends(is_auth)):
    return controller.delete_task(task_id, db, user)