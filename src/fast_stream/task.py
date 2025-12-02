from typing import Annotated

from faststream import Depends
from faststream.nats import NatsRouter
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.functions import count

from src.database import get_async_session
from src.models import TaskModel
from src.schemas.user import UserStats, UserStatsRequest, UserStatsResponse

router = NatsRouter()


@router.subscriber('user.{user_id}.stats')
async def get_user_stats(
    session: Annotated[AsyncSession, Depends(get_async_session)],
    msg: UserStatsRequest,
) -> UserStatsResponse:
    """Handles user registration."""

    user_task_executor_count_stmt = select(count(TaskModel.id)).where(TaskModel.executor_id == msg.id)
    tasks_executor_count = await session.scalar(user_task_executor_count_stmt)
    user_task_watching_count_stmt = select(count(TaskModel.id)).where(TaskModel.watcher_id == msg.id)
    tasks_watching_count = await session.scalar(user_task_watching_count_stmt)
    return UserStatsResponse(
        payload=UserStats(
            id=msg.id,
            full_name=msg.full_name,
            email=msg.email,
            tasks_executor_count=tasks_executor_count,
            tasks_watching_count=tasks_watching_count,
        )
    )
