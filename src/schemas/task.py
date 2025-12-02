from enum import Enum  # noqa: INP001

from pydantic import UUID4, BaseModel, Field, field_validator

from src.schemas.response import BaseCreateResponse, BaseResponse


class StatusEnum(str, Enum):
    TODO = 'todo'
    IN_PROGRESS = 'in_progress'
    DONE = 'done'


class TaskID(BaseModel):
    id: UUID4


class CreateTaskRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    description: str
    status: StatusEnum = StatusEnum.TODO
    author_id: UUID4
    assignee_id: UUID4 | None
    column_id: UUID4 | None
    sprint_id: UUID4 | None
    board_id: UUID4 | None
    group_id: UUID4 | None

    @classmethod
    @field_validator('title')
    def validate_title_length(
        cls,
        v: str,
    ) -> str:
        if len(v) < 3:  # noqa: PLR2004
            msg = 'The title must be longer than 3 characters.'
            raise ValueError(msg)
        if len(v) > 200:  # noqa: PLR2004
            msg = 'The title must not exceed 200 characters.'
            raise ValueError(msg)
        return v

    @classmethod
    @field_validator('description')
    def validate_description(
        cls,
        v: str,
    ) -> str:
        if v and any(char in v for char in ['<', '>', 'script']):
            msg = 'The description contains invalid characters.'
            raise ValueError(msg)
        return v


class TaskPartialUpdateRequest(BaseModel):
    title: str | None = Field(..., min_length=3, max_length=200)
    description: str | None
    status: StatusEnum | None
    author_id: UUID4 | None
    assignee_id: UUID4 | None
    column_id: UUID4 | None
    sprint_id: UUID4 | None
    board_id: UUID4 | None
    group_id: UUID4 | None

    @classmethod
    @field_validator('title')
    def validate_title_length(
        cls,
        v: str,
    ) -> str:
        if v is not None and len(v) < 3:  # noqa: PLR2004
            msg = 'The title must be longer than 3 characters.'
            raise ValueError(msg)
        return v


class TaskDB(TaskID, CreateTaskRequest):
    pass


class CreateTaskResponse(BaseCreateResponse):
    payload: TaskDB


class TaskResponse(BaseResponse):
    payload: TaskDB
