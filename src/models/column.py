from uuid import UUID

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from src.models import BaseModel
from src.models.mixins import UuidPkMixin
from src.schemas.column import ColumnDB


class ColumnModel(
    BaseModel,
    UuidPkMixin,
):
    __tablename__ = 'columns'
    name: Mapped[str] = mapped_column(
        String(100),
        comment='Название столбца.',
    )
    board_id: Mapped[UUID] = mapped_column(
        ForeignKey('boards.id'),
        comment='Внешний ключ с таблицей boards.',
    )

    def to_schema(
        self,
    ) -> ColumnDB:
        return ColumnDB(**self.__dict__)
