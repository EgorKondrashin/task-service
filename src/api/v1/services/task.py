from typing import TYPE_CHECKING

from pydantic import UUID4

from src.schemas.task import CreateTaskRequest, TaskDB, TaskPartialUpdateRequest
from src.utils.constants import TASK_NOT_FOUND_MSG
from src.utils.service import BaseService, transaction_mode

if TYPE_CHECKING:
    from src.models import TaskModel


class TaskService(BaseService):
    _repo: str = 'task'

    @transaction_mode
    async def create_task(
        self,
        task: CreateTaskRequest,
    ) -> TaskDB:
        created_task: TaskModel = await self.uow.task.add_one_and_get_obj(**task.model_dump())
        return created_task.to_schema()

    @transaction_mode
    async def get_task_by_id(
        self,
        task_id: UUID4,
    ) -> TaskDB:
        task: TaskModel | None = await self.uow.task.get_by_filter_one_or_none(id=task_id)
        self.check_existence(obj=task, details=TASK_NOT_FOUND_MSG)
        return task.to_schema()

    @transaction_mode
    async def update_task(
        self,
        task_id: UUID4,
        task: TaskPartialUpdateRequest,
    ) -> TaskDB:
        task: TaskModel | None = await self.uow.task.update_one_by_id(
            obj_id=task_id,
            **task.model_dump(exclude_none=True),
        )
        self.check_existence(obj=task, details=TASK_NOT_FOUND_MSG)
        return task.to_schema()

    @transaction_mode
    async def delete_task(
        self,
        task_id: UUID4,
    ) -> None:
        await self.uow.task.delete_by_filter(id=task_id)
