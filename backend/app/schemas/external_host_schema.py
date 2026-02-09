from datetime import datetime
from ipaddress import IPv4Network
from pydantic import BaseModel, Field
from typing import List, Optional

from app.schemas.censys_schema import Location, NetworkService
from app.schemas.virustotal_schema import Vendor


class ExternalHost(BaseModel):
    abuseipdb_confidence_score: int = Field(
        description="Abuse confidence score from AbuseIPDB"
    )
    autonomous_system_owner: str = Field(description="Owner of the autonomous system")
    network: IPv4Network = Field(description="Network address")
    hostnames: List[str] = Field(default=[], description="List of hostnames")
    ip_address: str = Field(description="IP address")
    is_public: bool = Field(description="Whether the host is public")
    is_tor: bool = Field(description="Whether the host is a Tor exit node")
    is_whitelisted: Optional[bool] = Field(
        description="Whether the host is whitelisted"
    )
    last_analysis_date: datetime = Field(description="Last analysis date")
    location: Location = Field(description="Location information")
    network_services: List[NetworkService] = Field(
        default=[], description="List of network services"
    )
    virustotal_reputation_score: int = Field(
        description="Reputation score from VirusTotal"
    )
    vendors_detections: List[Vendor] = Field(
        default=[], description="List of vendor detections"
    )
