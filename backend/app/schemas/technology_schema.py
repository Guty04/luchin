from pydantic import BaseModel, Field


class Technology(BaseModel):
    name: str = Field(..., description="Name of the technology")
    version: str = Field(..., description="Version of the technology")
