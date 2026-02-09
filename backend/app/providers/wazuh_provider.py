from logging import Logger, getLogger
from requests import Response, get, post
from requests.exceptions import HTTPError, Timeout
from requests.auth import HTTPBasicAuth
from typing import Any, Dict

from app.constants import WAZUH_API_URL
from app.configuration import settings

from app.providers.threat_intelligence_provider import ThreatIntelligenceProvider
from app.schemas import Agent

logger: Logger = getLogger(__name__)


class WazuhProvider(ThreatIntelligenceProvider):
    """
    Wazuh API client for threat intelligence.
    """

    def get_auth_token(self) -> str:
        """
        Authenticate with the Wazuh API and retrieve an access token.
        """
        try:
            credentials = HTTPBasicAuth(
                settings.WAZUH_USER.get_secret_value(),
                settings.WAZUH_PASSWORD.get_secret_value(),
            )
            access_token_request: Response = post(
                url=WAZUH_API_URL + "/security/user/authenticate?raw=true",
                auth=credentials,
                verify=False,
            )

            access_token_request.raise_for_status()

            access_token: str = access_token_request.text.strip()

            return access_token
        except Timeout:
            raise Timeout("The request to Wazuh timed out.")

        except HTTPError as http_error:
            if http_error.response.status_code == 401:
                raise HTTPError("Authentication failed with Wazuh API.")

            raise HTTPError(f"HTTP error occurred: {http_error}")

        except Exception as err:
            logger.error(f"An error occurred: {err}")
            raise Exception(
                "An unexpected error occurred while fetching data from Wazuh."
            )

    def get_information(self, ip_address: str) -> Agent:
        """
        Fetch information about an agent from the Wazuh API.
        """
        try:
            access_token: str = self.get_auth_token()

            information_request: Response = get(
                url=WAZUH_API_URL + f"/agents/?ip={ip_address}",
                headers={"Authorization": f"Bearer {access_token}"},
                verify=False,
            )

            information_request.raise_for_status()

            information_response: Dict[str, Any] = information_request.json()

            try:
                return Agent(**information_response["data"]["affected_items"][0])

            except Exception as error:
                logger.error(
                    f"Failed to parse Wazuh response for {ip_address}: {error}"
                )
                raise ValueError("Invalid response format from Wazuh.")

        except Timeout:
            raise Timeout("The request to Wazuh timed out.")

        except HTTPError as http_error:
            raise HTTPError(f"HTTP error occurred: {http_error}")

        except Exception as error:
            logger.error(f"An error occurred: {error}")
            raise Exception(
                "An unexpected error occurred while fetching data from Wazuh."
            )
