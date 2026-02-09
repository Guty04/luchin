from typing import List
from pydantic import BaseModel


class OsInfo(BaseModel):
    arch: str
    codename: str
    name: str
    version: str


class Agent(BaseModel):
    id: str
    group: List[str]
    name: str
    os: OsInfo
