from sqlalchemy import (
    Column,
    Integer,
    String
)

from app.models.base import Base


class FirewallRule(Base):

    __tablename__ = "firewall_rules"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    ip = Column(
        String,
        unique=True,
        nullable=False
    )

    action = Column(
        String
    )

    reason = Column(
        String
    )