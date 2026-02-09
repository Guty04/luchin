from typing import List

from pydantic import BaseModel, EmailStr, Field


class Dependency(BaseModel):
    akronym: str = Field(description="Acronym of the dependency")
    color: str = Field(description="Color associated with the dependency")
    name: str = Field(description="Name of the dependency")
    network: str = Field(description="Network information of the dependency")
    owners: List[EmailStr] = Field(description="List of owners of the dependency")
