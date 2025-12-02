from pydantic import UUID4, BaseModel, Field  # noqa: INP001

from src.schemas.response import BaseCreateResponse, BaseResponse


class BoardID(BaseModel):
    id: UUID4


class CreateBoardRequest(BaseModel):
    name: str = Field(max_length=100)


class BoardDB(BoardID, CreateBoardRequest):
    pass


class CreateBoardResponse(BaseCreateResponse):
    payload: BoardDB


class BoardResponse(BaseResponse):
    payload: BoardDB
