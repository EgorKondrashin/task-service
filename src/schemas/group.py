from pydantic import UUID4, BaseModel, Field  # noqa: INP001

from src.schemas.response import BaseCreateResponse, BaseResponse


class GroupID(BaseModel):
    id: UUID4


class CreateGroupRequest(BaseModel):
    name: str = Field(max_length=100)


class GroupDB(GroupID, CreateGroupRequest):
    pass


class CreateGroupResponse(BaseCreateResponse):
    payload: GroupDB


class GroupResponse(BaseResponse):
    payload: GroupDB
