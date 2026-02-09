from typing import List


from sqlalchemy.orm import Mapped, mapped_column, relationship


from app.models.base import Base
from app.models.incident import Incident


class Host(Base):

    id: Mapped[int] = mapped_column(primary_key=True)
    ip_address: Mapped[str] = mapped_column()
    incident_historial: Mapped[List[Incident]] = relationship()

    def get_historial(self):
        return self.incident_historial
