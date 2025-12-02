from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Depends
from pydantic import UUID4
from starlette.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT

from src.api.v1.services import ColumnService
from src.schemas.column import (
    ColumnDB,
    ColumnResponse,
    CreateColumnRequest,
    CreateColumnResponse,
)

router = APIRouter(prefix='/column')


@router.post(
    path='/',
    status_code=HTTP_201_CREATED,
)
async def create_column(
    column: CreateColumnRequest,
    service: Annotated[ColumnService, Depends()],
) -> CreateColumnResponse:
    created_column: ColumnDB = await service.create_column(column)
    return CreateColumnResponse(payload=created_column)


@router.get(
    path='/{column_id}',
    status_code=HTTP_200_OK,
)
async def get_column(
    column_id: UUID4,
    service: Annotated[ColumnService, Depends()],
) -> ColumnResponse:
    column: ColumnDB | None = await service.get_column_by_id(column_id)
    return ColumnResponse(payload=column)


@router.delete(
    path='/{column_id}',
    status_code=HTTP_204_NO_CONTENT,
)
async def delete_column(
    column_id: UUID4,
    service: Annotated[ColumnService, Depends()],
) -> None:
    await service.delete_column(column_id)
