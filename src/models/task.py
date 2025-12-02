from enum import Enum as PyEnum
from uuid import UUID

from sqlalchemy import Enum as SQLAlchemyEnum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.models import BaseModel
from src.models.mixins import CreatedAtMixin, UuidPkMixin
from src.schemas.task import TaskDB


class TaskStatusEnum(PyEnum):
    todo = 'todo'
    in_progress = 'in_progress'
    done = 'done'


class TaskModel(
    BaseModel,
    UuidPkMixin,
    CreatedAtMixin,
):
    __tablename__ = 'tasks'
    title: Mapped[str] = mapped_column(
        String(255),
        comment='Название задачи.',
    )
    description: Mapped[str] = mapped_column(
        Text,
        comment='Описание задачи.',
    )
    status: Mapped[TaskStatusEnum] = mapped_column(
        SQLAlchemyEnum(
            TaskStatusEnum,
            name='task_status',
        ),
        default=TaskStatusEnum.todo,
        server_default='todo',
    )
    author_id: Mapped[UUID] = mapped_column(
        comment='ID пользователя, автора задачи.',
        index=True,
    )
    assignee_id: Mapped[UUID | None] = mapped_column(
        comment='ID пользователя, ответственного за выполнение задачи.',
        index=True,
    )
    column_id: Mapped[UUID | None] = mapped_column(
        ForeignKey('columns.id'),
        comment='Внешний ключ с таблицей columns.',
    )
    sprint_id: Mapped[UUID | None] = mapped_column(
        ForeignKey('sprints.id'),
        comment='Внешний ключ с таблицей sprints.',
        index=True,
    )
    board_id: Mapped[UUID | None] = mapped_column(
        ForeignKey('boards.id'),
        comment='Внешний ключ с таблицей boards.',
        index=True,
    )
    group_id: Mapped[UUID | None] = mapped_column(
        ForeignKey('groups.id'),
        comment='Внешний ключ с таблицей groups.',
        index=True,
    )
    executor_id: Mapped[UUID | None] = mapped_column(
        comment='ID пользователя, выполняющего задачу.',
        index=True,
    )
    watcher_id: Mapped[UUID | None] = mapped_column(
        comment='ID пользователя, наблюдающего за задачей.',
        index=True,
    )

    def to_schema(
        self,
    ) -> TaskDB:
        return TaskDB(**self.__dict__)
