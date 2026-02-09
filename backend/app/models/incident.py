from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, ForeignKey, func


from app.models.base import Base
from app.models.state import State


class Incident(Base):
    """
    Represents an incident in the system.
    Inherits from Base, which provides common functionality for all models.
    """

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    description: Mapped[str] = mapped_column()
    state: Mapped[State] = relationship()

    host_id: Mapped[int] = mapped_column(ForeignKey("host.id"))
