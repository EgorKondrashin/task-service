from datetime import date

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from src.models import BaseModel
from src.models.mixins import UuidPkMixin
from src.schemas.sprint import SprintDB


class SprintModel(
    BaseModel,
    UuidPkMixin,
):
    __tablename__ = 'sprints'
    name: Mapped[str] = mapped_column(
        String(100),
        comment='Название спринта.',
    )
    start_date: Mapped[date] = mapped_column(
        comment='Дата начала спринта.',
    )
    end_date: Mapped[date] = mapped_column(
        comment='Дата окончания спринта.',
    )

    def to_schema(
        self,
    ) -> SprintDB:
        return SprintDB(**self.__dict__)
