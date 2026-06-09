from sqlalchemy import (
    Column,
    Integer,
    String
)

from app.models.base import Base


class Alert(Base):

    __tablename__ = "alerts"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    email = Column(
        String
    )

    ip = Column(
        String
    )

    country = Column(
        String
    )

    severity = Column(
        String
    )

    message = Column(
        String
    )