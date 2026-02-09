from logging import Logger, getLogger
from requests import Response, get
from requests.exceptions import HTTPError, Timeout
from typing import Dict, Any

from app.configuration import settings
from app.constants import ABUSE_IP_API_URL
from app.providers.threat_intelligence_provider import ThreatIntelligenceProvider
from app.schemas import Reputation

logger: Logger = getLogger(__name__)


class AbuseIPProvider(ThreatIntelligenceProvider):
    """
    Provider to fetch information from the AbuseIPDB API.
    """

    def get_information(self, ip_address: str) -> Reputation:
        """
        Fetches information about an IP address from the AbuseIPDB API.
        """
        try:
            request: Response = get(
                url=f"{ABUSE_IP_API_URL}/check",
                params={"ipAddress": ip_address, "maxAgeInDays": 90},
                headers={
                    "Accept": "application/json",
                    "Key": settings.API_KEY_ABUSEIPDB.get_secret_value(),
                },
            )

            request.raise_for_status()

            response: Dict[str, Any] = request.json()

            try:
                return Reputation(**response["data"])

            except Exception as e:
                logger.error(
                    f"Failed to parse AbuseIPDB response for {ip_address}: {e}"
                )
                raise ValueError("Invalid response format from AbuseIPDB.")

        except Timeout:
            raise Timeout("The request to AbuseIPDB timed out.")

        except HTTPError as http_err:
            if http_err.response.status_code == 429:
                raise HTTPError("Rate limit exceeded for AbuseIPDB API.")

            raise HTTPError(f"HTTP error occurred: {http_err}")

        except Exception as err:
            logger.error(f"An error occurred: {err}")
            raise Exception(
                "An unexpected error occurred while fetching data from AbuseIPDB."
            )
