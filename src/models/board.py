from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from src.models import BaseModel
from src.models.mixins import UuidPkMixin
from src.schemas.board import BoardDB


class BoardModel(
    BaseModel,
    UuidPkMixin,
):
    __tablename__ = 'boards'
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        comment='Название доски.',
    )

    def to_schema(
        self,
    ) -> BoardDB:
        return BoardDB(**self.__dict__)
