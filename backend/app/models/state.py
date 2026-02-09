from app.models.base import Base

from sqlalchemy.orm import Mapped, mapped_column


class State(Base):

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    description: Mapped[str] = mapped_column()
