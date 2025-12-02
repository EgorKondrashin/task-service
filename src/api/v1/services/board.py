from typing import TYPE_CHECKING

from pydantic import UUID4

from src.schemas.board import BoardDB, CreateBoardRequest
from src.utils.constants import BOARD_NOT_FOUND_MSG
from src.utils.service import BaseService, transaction_mode

if TYPE_CHECKING:
    from src.models import BoardModel


class BoardService(BaseService):
    _repo: str = 'board'

    @transaction_mode
    async def create_board(
        self,
        board: CreateBoardRequest,
    ) -> BoardDB:
        created_board: BoardModel = await self.uow.board.add_one_and_get_obj(**board.model_dump())
        return created_board.to_schema()

    @transaction_mode
    async def get_board_by_id(
        self,
        board_id: UUID4,
    ) -> BoardDB:
        board: BoardModel | None = await self.uow.board.get_by_filter_one_or_none(id=board_id)
        self.check_existence(obj=board, details=BOARD_NOT_FOUND_MSG)
        return board.to_schema()

    @transaction_mode
    async def delete_board(
        self,
        board_id: UUID4,
    ) -> None:
        await self.uow.board.delete_by_filter(id=board_id)
