from datetime import date  # noqa: INP001

from pydantic import UUID4, BaseModel, Field

from src.schemas.response import BaseCreateResponse, BaseResponse


class SprintID(BaseModel):
    id: UUID4


class CreateSprintRequest(BaseModel):
    name: str = Field(max_length=100)
    start_date: date
    end_date: date


class SprintDB(SprintID, CreateSprintRequest):
    pass


class CreateSprintResponse(BaseCreateResponse):
    payload: SprintDB


class SprintResponse(BaseResponse):
    payload: SprintDB
