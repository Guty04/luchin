from typing import Protocol
from pydantic import BaseModel


class ThreatIntelligenceProvider(Protocol):
    def get_information(self, ip_address: str) -> BaseModel:
        """
        Fetch information about the given IP address from the provider's API.

        Args:
            ip_address (str): The IP address to look up.
        """
        ...
