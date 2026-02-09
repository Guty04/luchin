from logging import Logger, getLogger
from requests import Response, get
from requests.exceptions import HTTPError, Timeout
from typing import Dict, Any


from app.configuration import settings
from app.constants import VIRUSTOTAL_API_URL
from app.providers.threat_intelligence_provider import ThreatIntelligenceProvider
from app.schemas import VirusTotal


logger: Logger = getLogger(__name__)


class VirusTotalProvider(ThreatIntelligenceProvider):
    """
    Provider to fetch information from the VirusTotal API.
    """

    def get_information(self, ip_address: str) -> VirusTotal:
        """
        Fetch information about an IP address from the VirusTotal API.
        """
        try:
            request: Response = get(
                url=f"{VIRUSTOTAL_API_URL}/ip_addresses/{ip_address}",
                headers={
                    "Accept": "application/json",
                    "X-Apikey": settings.API_KEY_VIRUSTOTAL.get_secret_value(),
                },
            )

            request.raise_for_status()

            response: Dict[str, Any] = request.json()

            try:
                return VirusTotal(**response["data"]["attributes"])

            except Exception as e:
                logger.error(
                    f"Failed to parse VirusTotal response for {ip_address}: {e}"
                )
                raise ValueError("Invalid response format from VirusTotal.")

        except Timeout:
            raise Timeout("The request to VirusTotal timed out.")

        except HTTPError as http_error:
            if http_error.response.status_code == 429:
                raise HTTPError("VirusTotal API rate limit exceeded.")

            raise HTTPError(f"HTTP error: {http_error}")

        except Exception as err:
            logger.error(f"An error occurred: {err}")
            raise Exception(
                "An unexpected error occurred while fetching data from VirusTotal."
            )
