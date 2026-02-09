from pydantic import BaseModel
from typing import List

from app.schemas.internal_host_schema import InternalHost


class ResponseSchema(BaseModel):
    hosts: List[InternalHost]
    hosts_queried: int
    hosts_founded: int
