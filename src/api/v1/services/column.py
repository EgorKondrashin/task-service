from typing import TYPE_CHECKING

from pydantic import UUID4

from src.schemas.column import ColumnDB, CreateColumnRequest
from src.utils.constants import COLUMN_NOT_FOUND_MSG
from src.utils.service import BaseService, transaction_mode

if TYPE_CHECKING:
    from src.models import ColumnModel


class ColumnService(BaseService):
    _repo: str = 'column'

    @transaction_mode
    async def create_column(
        self,
        column: CreateColumnRequest,
    ) -> ColumnDB:
        created_column: ColumnModel = await self.uow.column.add_one_and_get_obj(**column.model_dump())
        return created_column.to_schema()

    @transaction_mode
    async def get_column_by_id(
        self,
        column_id: UUID4,
    ) -> ColumnDB:
        column: ColumnModel | None = await self.uow.column.get_by_filter_one_or_none(id=column_id)
        self.check_existence(obj=column, details=COLUMN_NOT_FOUND_MSG)
        return column.to_schema()

    @transaction_mode
    async def delete_column(
        self,
        column_id: UUID4,
    ) -> None:
        await self.uow.column.delete_by_filter(id=column_id)
