from typing import List

from pydantic import BaseModel

from app.schemas.internal_host_schema import InternalHost
from app.schemas.external_host_schema import ExternalHost

class Case(BaseModel):
    atacked_hosts: List[InternalHost] = []
    atacker_host: ExternalHost
    description: str
    title: str