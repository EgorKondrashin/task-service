from pydantic import UUID4, BaseModel, Field  # noqa: INP001

from src.schemas.response import BaseCreateResponse, BaseResponse


class ColumnID(BaseModel):
    id: UUID4


class CreateColumnRequest(BaseModel):
    name: str = Field(max_length=100)
    board_id: UUID4


class ColumnDB(ColumnID, CreateColumnRequest):
    pass


class CreateColumnResponse(BaseCreateResponse):
    payload: ColumnDB


class ColumnResponse(BaseResponse):
    payload: ColumnDB
