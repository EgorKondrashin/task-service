from typing import TYPE_CHECKING

from pydantic import UUID4

from src.schemas.sprint import CreateSprintRequest, SprintDB
from src.utils.constants import SPRINT_NOT_FOUND_MSG
from src.utils.service import BaseService, transaction_mode

if TYPE_CHECKING:
    from src.models import SprintModel


class SprintService(BaseService):
    _repo: str = 'sprint'

    @transaction_mode
    async def create_sprint(
        self,
        sprint: CreateSprintRequest,
    ) -> SprintDB:
        created_sprint: SprintModel = await self.uow.sprint.add_one_and_get_obj(**sprint.model_dump())
        return created_sprint.to_schema()

    @transaction_mode
    async def get_sprint_by_id(
        self,
        sprint_id: UUID4,
    ) -> SprintDB:
        sprint: SprintModel | None = await self.uow.sprint.get_by_filter_one_or_none(id=sprint_id)
        self.check_existence(obj=sprint, details=SPRINT_NOT_FOUND_MSG)
        return sprint.to_schema()

    @transaction_mode
    async def delete_sprint(
        self,
        sprint_id: UUID4,
    ) -> None:
        await self.uow.sprint.delete_by_filter(id=sprint_id)
