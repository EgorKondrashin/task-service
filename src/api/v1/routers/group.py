from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Depends
from pydantic import UUID4
from starlette.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT

from src.api.v1.services import GroupService
from src.schemas.group import (
    CreateGroupRequest,
    CreateGroupResponse,
    GroupDB,
    GroupResponse,
)

router = APIRouter(prefix='/group')


@router.post(
    path='/',
    status_code=HTTP_201_CREATED,
)
async def create_group(
    group: CreateGroupRequest,
    service: Annotated[GroupService, Depends()],
) -> CreateGroupResponse:
    created_group: GroupDB = await service.create_group(group)
    return CreateGroupResponse(payload=created_group)


@router.get(
    path='/{group_id}',
    status_code=HTTP_200_OK,
)
async def get_group(
    group_id: UUID4,
    service: Annotated[GroupService, Depends()],
) -> GroupResponse:
    group: GroupDB | None = await service.get_group_by_id(group_id)
    return GroupResponse(payload=group)


@router.delete(
    path='/{group_id}',
    status_code=HTTP_204_NO_CONTENT,
)
async def delete_group(
    group_id: UUID4,
    service: Annotated[GroupService, Depends()],
) -> None:
    await service.delete_group(group_id)
