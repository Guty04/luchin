from ipaddress import IPv4Address
from pydantic import BaseModel, Field
from typing import List, Optional

from app.schemas.dependency_schema import Dependency
from app.schemas.censys_schema import NetworkService
from app.schemas.technology_schema import Technology
from app.schemas.wazuh_schema import Agent


class InternalHost(BaseModel):
    ip_address: IPv4Address = Field(description="IP address of the internal host")
    hostname: Optional[str] = Field(
        description="Hostname of the internal host", default=None
    )
    alias: Optional[str] = Field(description="", default=None)
    dependency: Dependency = Field(description="Dependency information")
    network_services: Optional[List[NetworkService]] = Field(
        default=None, description="List of network services"
    )
    wazuh_agent: Optional[Agent] = Field(
        default=None, description="Wazuh agent information"
    )
    technologies: Optional[List[Technology]] = Field(
        default=None, description="List of technologies associated with the service"
    )
