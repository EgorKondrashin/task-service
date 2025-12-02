from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from src.models import BaseModel
from src.models.mixins import UuidPkMixin
from src.schemas.group import GroupDB


class GroupModel(
    BaseModel,
    UuidPkMixin,
):
    __tablename__ = 'groups'
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        comment='Название группы.',
    )

    def to_schema(
        self,
    ) -> GroupDB:
        return GroupDB(**self.__dict__)
