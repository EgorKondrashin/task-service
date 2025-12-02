from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Depends
from pydantic import UUID4
from starlette.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT

from src.api.v1.services import SprintService
from src.schemas.sprint import (
    CreateSprintRequest,
    CreateSprintResponse,
    SprintDB,
    SprintResponse,
)

router = APIRouter(prefix='/sprint')


@router.post(
    path='/',
    status_code=HTTP_201_CREATED,
)
async def create_sprint(
    sprint: CreateSprintRequest,
    service: Annotated[SprintService, Depends()],
) -> CreateSprintResponse:
    created_sprint: SprintDB = await service.create_sprint(sprint)
    return CreateSprintResponse(payload=created_sprint)


@router.get(
    path='/{sprint_id}',
    status_code=HTTP_200_OK,
)
async def get_sprint(
    sprint_id: UUID4,
    service: Annotated[SprintService, Depends()],
) -> SprintResponse:
    sprint: SprintDB | None = await service.get_sprint_by_id(sprint_id)
    return SprintResponse(payload=sprint)


@router.delete(
    path='/{sprint_id}',
    status_code=HTTP_204_NO_CONTENT,
)
async def delete_sprint(
    sprint_id: UUID4,
    service: Annotated[SprintService, Depends()],
) -> None:
    await service.delete_sprint(sprint_id)
