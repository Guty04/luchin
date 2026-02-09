from typing import Optional, List
from pydantic import BaseModel, EmailStr, computed_field

from app.enums import Dependency as DependencyEnum


class DependencyWiki(BaseModel):
    akronym: str
    network: str
    original_name: Optional[str] = None
    owner: List[EmailStr]

    @computed_field
    @property
    def name(self) -> str:
        if self.original_name and self.original_name != self.akronym:
            return self.original_name

        actual_akronym: str = self.akronym

        if self.akronym == "PSYCHE":
            actual_akronym = "PSICOLOGIA"
        elif self.akronym == "ECO":
            actual_akronym = "FCE"
        elif self.akronym == "CEA":
            actual_akronym = "FCS"
        elif self.akronym == "MEDICINA":
            actual_akronym = "FCM"

        return (
            DependencyEnum[actual_akronym].value
            if actual_akronym in DependencyEnum.__members__
            else actual_akronym
        )
