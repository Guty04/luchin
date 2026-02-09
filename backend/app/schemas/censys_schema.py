from typing import List, Optional
from pydantic import BaseModel, Field


class Coordinates(BaseModel):
    latitude: float = Field(description="Latitude of the location")
    longitude: float = Field(description="Longitude of the location")


class Location(BaseModel):
    continent: str = Field(description="Continent of the location")
    country: str = Field(description="Country of the location")
    city: str = Field(description="City of the location")
    province: str = Field(description="Province of the location")
    postal_code: Optional[str] = Field(None, description="Postal code of the location")
    coordinates: Coordinates = Field(description="Coordinates of the location")


class NetworkService(BaseModel):
    port: int = Field(description="Port number of the network service")
    protocol: str = Field(description="Protocol used by the network service")
    transport_protocol: str = Field(
        description="Transport protocol used by the network service"
    )


class Censys(BaseModel):
    location: Location = Field(description="Location information")
    network_services: Optional[List[NetworkService]] = Field(
        default=None, description="List of network services"
    )
