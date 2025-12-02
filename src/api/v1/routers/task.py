from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Depends
from pydantic import UUID4
from starlette.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT

from src.api.v1.services import TaskService
from src.schemas.task import (
    CreateTaskRequest,
    CreateTaskResponse,
    TaskDB,
    TaskPartialUpdateRequest,
    TaskResponse,
)

router = APIRouter(prefix='/task')


@router.post(
    path='/',
    status_code=HTTP_201_CREATED,
)
async def create_task(
    task: CreateTaskRequest,
    service: Annotated[TaskService, Depends()],
) -> CreateTaskResponse:
    created_task: TaskDB = await service.create_task(task)
    return CreateTaskResponse(payload=created_task)


@router.get(
    path='/{task_id}',
    status_code=HTTP_200_OK,
)
async def get_task(
    task_id: UUID4,
    service: Annotated[TaskService, Depends()],
) -> TaskResponse:
    task: TaskDB | None = await service.get_task_by_id(task_id)
    return TaskResponse(payload=task)


@router.patch(
    path='/{task_id}',
    status_code=HTTP_200_OK,
)
async def update_task(
    task_id: UUID4,
    task: TaskPartialUpdateRequest,
    service: Annotated[TaskService, Depends()],
) -> TaskResponse:
    updated_task: TaskDB = await service.update_task(task_id, task)
    return TaskResponse(payload=updated_task)


@router.delete(
    path='/{task_id}',
    status_code=HTTP_204_NO_CONTENT,
)
async def delete_task(
    task_id: UUID4,
    service: Annotated[TaskService, Depends()],
) -> None:
    await service.delete_task(task_id)
