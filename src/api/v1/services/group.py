from typing import TYPE_CHECKING

from pydantic import UUID4

from src.schemas.group import CreateGroupRequest, GroupDB
from src.utils.constants import GROUP_NOT_FOUND_MSG
from src.utils.service import BaseService, transaction_mode

if TYPE_CHECKING:
    from src.models import GroupModel


class GroupService(BaseService):
    _repo: str = 'group'

    @transaction_mode
    async def create_group(
        self,
        group: CreateGroupRequest,
    ) -> GroupDB:
        created_group: GroupModel = await self.uow.group.add_one_and_get_obj(**group.model_dump())
        return created_group.to_schema()

    @transaction_mode
    async def get_group_by_id(
        self,
        group_id: UUID4,
    ) -> GroupDB:
        group: GroupModel | None = await self.uow.group.get_by_filter_one_or_none(id=group_id)
        self.check_existence(obj=group, details=GROUP_NOT_FOUND_MSG)
        return group.to_schema()

    @transaction_mode
    async def delete_group(
        self,
        group_id: UUID4,
    ) -> None:
        await self.uow.group.delete_by_filter(id=group_id)
