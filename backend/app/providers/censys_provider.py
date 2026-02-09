from logging import Logger, getLogger
from requests import get, Response
from requests.exceptions import HTTPError, Timeout
from typing import Any, Dict, Optional, List

from app.configuration import settings
from app.constants import CENSYS_API_URL
from app.providers.threat_intelligence_provider import ThreatIntelligenceProvider
from app.schemas.censys_schema import Censys, Location, NetworkService


logger: Logger = getLogger(__name__)


class CensysProvider(ThreatIntelligenceProvider):
    """
    Provider to fetch information from the Censys API.
    """

    def get_information(self, ip_address: str) -> Censys:
        """
        Fetch information about an IP address from the Censys API.
        """
        try:
            request: Response = get(
                url=f"{CENSYS_API_URL}/asset/host/{ip_address}",
                headers={
                    "Accept": "application/json",
                    "Authorization": f"Bearer {settings.API_KEY_CENSYS.get_secret_value()}",
                },
            )

            request.raise_for_status()

            response: Dict[str, Any] = request.json()["result"]["resource"]
            services: Optional[List[NetworkService]] = None

            try:
                if "services" in response:
                    services = [
                        NetworkService(**service) for service in response["services"]
                    ]

                return Censys(
                    location=Location(**response["location"]),
                    network_services=services,
                )

            except Exception as e:
                logger.error(f"Failed to parse Censys response for {ip_address}: {e}")
                raise ValueError("Invalid response format from Censys.")

        except Timeout:
            raise Timeout("The request to Censys timed out.")

        except HTTPError as http_error:
            if http_error.response.status_code == 404:
                raise HTTPError(f"No information found for IP address: {ip_address}")

            raise HTTPError(f"HTTP error occurred: {http_error}")

        except Exception as err:
            logger.error(f"An error occurred: {err}")
            raise Exception(
                "An unexpected error occurred while fetching data from Censys."
            )
