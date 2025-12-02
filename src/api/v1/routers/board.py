from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Depends
from pydantic import UUID4
from starlette.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT

from src.api.v1.services import BoardService
from src.schemas.board import (
    BoardDB,
    BoardResponse,
    CreateBoardRequest,
    CreateBoardResponse,
)

router = APIRouter(prefix='/board')


@router.post(
    path='/',
    status_code=HTTP_201_CREATED,
)
async def create_board(
    board: CreateBoardRequest,
    service: Annotated[BoardService, Depends()],
) -> CreateBoardResponse:
    created_board: BoardDB = await service.create_board(board)
    return CreateBoardResponse(payload=created_board)


@router.get(
    path='/{board_id}',
    status_code=HTTP_200_OK,
)
async def get_board(
    board_id: UUID4,
    service: Annotated[BoardService, Depends()],
) -> BoardResponse:
    board: BoardDB | None = await service.get_board_by_id(board_id)
    return BoardResponse(payload=board)


@router.delete(
    path='/{board_id}',
    status_code=HTTP_204_NO_CONTENT,
)
async def delete_board(
    board_id: UUID4,
    service: Annotated[BoardService, Depends()],
) -> None:
    await service.delete_board(board_id)
