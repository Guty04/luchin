from typing import List, Optional
from pydantic import BaseModel, Field


class Reputation(BaseModel):
    abuseipdb_confidence_score: int = Field(
        description="Abuse confidence score", validation_alias="abuseConfidenceScore"
    )
    hostnames: List[str] = Field(
        description="List of hostnames associated with the IP address"
    )
    is_public: bool = Field(
        description="Whether the host is public", validation_alias="isPublic"
    )
    is_tor: bool = Field(
        description="Whether the host is a Tor exit node", validation_alias="isTor"
    )
    is_whitelisted: Optional[bool] = Field(
        description="Whether the host is whitelisted", validation_alias="isWhitelisted"
    )
