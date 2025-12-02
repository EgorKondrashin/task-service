__all__ = [
    'router',
]

import asyncio
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from loguru import logger
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.status import HTTP_200_OK, HTTP_400_BAD_REQUEST

from src.api.v1.routers import (
    v1_board_router,
    v1_column_router,
    v1_group_router,
    v1_sprint_router,
    v1_task_router,
)
from src.database.db import get_async_session
from src.metadata import ERRORS_MAP
from src.schemas.response import BaseResponse

router = APIRouter()
router.include_router(v1_board_router, prefix='/v1', tags=['Board | v1'])
router.include_router(v1_column_router, prefix='/v1', tags=['Column | v1'])
router.include_router(v1_group_router, prefix='/v1', tags=['Group | v1'])
router.include_router(v1_sprint_router, prefix='/v1', tags=['Sprint | v1'])
router.include_router(v1_task_router, prefix='/v1', tags=['Task | v1'])


@router.get(
    path='/healthz',
    tags=['healthz'],
    status_code=HTTP_200_OK,
)
async def health_check(
    session: Annotated[AsyncSession, Depends(get_async_session)],
) -> BaseResponse:
    async def check_service(service: str) -> None:
        try:
            if service == 'postgres':
                await session.execute(text('SELECT 1'))
        except Exception as exc:  # noqa: BLE001
            logger.error(f'Health check failed with error: {exc}')
            raise HTTPException(status_code=HTTP_400_BAD_REQUEST, detail=ERRORS_MAP.get(service))  # noqa: B904

    await asyncio.gather(
        *[
            check_service('postgres'),
        ]
    )

    return BaseResponse()
