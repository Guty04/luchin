from logging import Logger, getLogger
from requests import get, Response
from requests.exceptions import HTTPError, Timeout
from typing import Any, Dict, List

from app.configuration import settings
from app.constants import WHATCMS_API_URL
from app.schemas import Technology

logger: Logger = getLogger(__name__)


class TechnologyProvider:
    """
    WhatCMS API client for technology detection.
    """

    def get_information(self, url: str) -> List[Technology]:
        """
        Fetch information about a website from the WhatCMS API.
        """
        technologies: List[Technology] = []
        try:
            request: Response = get(
                url=f"{WHATCMS_API_URL}/Tech/?key={settings.API_KEY_WHATCMS.get_secret_value()}&url={url}",
            )

            request.raise_for_status()

            response: Dict[str, Any] = request.json()

            try:
                for technology in response["results"]:
                    if "Operating System" not in technology["categories"]:
                        technologies.append(Technology(**technology))

                return technologies

            except Exception as e:
                logger.error(f"  {url}: {e}")
                raise ValueError("Invalid response format from WhatCMS.")

        except Timeout:
            raise Timeout("The request to WhatCMS timed out.")

        except HTTPError as http_error:
            if http_error.response.status_code == 404:
                raise HTTPError(f"No information found for URL: {url}")

            raise HTTPError(f"HTTP error occurred: {http_error}")

        except Exception as err:
            logger.error(f"An error occurred: {err}")
            raise Exception(
                "An unexpected error occurred while fetching data from WhatCMS."
            )
