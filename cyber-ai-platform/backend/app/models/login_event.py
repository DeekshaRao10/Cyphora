from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean
)

from app.models.base import Base


class LoginEvent(Base):

    __tablename__ = "login_events"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    email = Column(
        String,
        nullable=False
    )

    ip = Column(
        String
    )

    country = Column(
        String
    )

    threat_score = Column(
        Integer
    )

    decision = Column(
        String
    )

    reason = Column(
        String
    )

    executed = Column(
        Boolean
    )