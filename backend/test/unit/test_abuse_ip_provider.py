from unittest.mock import MagicMock, patch
import pytest
from requests.exceptions import HTTPError, Timeout

from app.schemas.abuse_ip_schema import Reputation
from app.providers.abuse_ip_provider import AbuseIPProvider


# Caso de prueba 1: Respuesta exitosa de la API
def test_get_information_success():

    mock_response = MagicMock()

    mock_response.json.return_value = {
        "data": {
            "ipAddress": "192.168.1.1",
            "isPublic": True,
            "ipVersion": 4,
            "isWhitelisted": False,
            "abuseConfidenceScore": 100,
            "countryCode": "CN",
            "countryName": "China",
            "usageType": "Data Center/Web Hosting/Transit",
            "isp": "Tencent Cloud Computing (Beijing) Co. Ltd",
            "domain": "tencent.com",
            "hostnames": [],
            "isTor": False,
            "totalReports": 1,
            "numDistinctUsers": 1,
            "lastReportedAt": "2018-12-20T20:55:14+00:00",
            "reports": [
                {
                    "reportedAt": "2018-12-20T20:55:14+00:00",
                    "comment": "Dec 20 20:55:14 srv206 sshd[13937]: Invalid user oracle from 118.25.6.39",
                    "categories": [18, 22],
                    "reporterId": 1,
                    "reporterCountryCode": "US",
                    "reporterCountryName": "United States",
                }
            ],
        }
    }

    mock_response.raise_for_status.return_value = None

    with patch("app.providers.abuse_ip_provider.get", return_value=mock_response):
        provider = AbuseIPProvider()
        reputation: Reputation = provider.get_information("192.168.1.1")

    assert isinstance(reputation, Reputation)
    assert reputation.abuseipdb_confidence_score == 100
    assert reputation.is_public == True


# Caso de prueba 2: Error en la respuesta de la API
def test_get_information_api_error():

    mock_response = MagicMock()
    mock_response.response.status_code = 429

    with pytest.raises(HTTPError):
        with patch(
            "app.providers.abuse_ip_provider.get",
            side_effect=HTTPError(response=mock_response),
        ):
            provider = AbuseIPProvider()
            provider.get_information("192.168.1.1")


# Caso de prueba 3: Timeout en la solicitud
def test_get_information_timeout():
    with pytest.raises(Timeout):
        with patch(
            "app.providers.abuse_ip_provider.get",
            side_effect=Timeout("The request to AbuseIPDB timed out."),
        ):
            provider = AbuseIPProvider()
            provider.get_information("192.168.1.1")


# Caso de prueba 4: Respuesta con datos incompletos
def test_get_information_incomplete_data():

    mock_response = MagicMock()
    mock_response.json.return_value = {"data": {"ipAddress": "192.168.1.1"}}
    mock_response.raise_for_status.return_value = None

    with patch("app.providers.abuse_ip_provider.get", return_value=mock_response):
        provider = AbuseIPProvider()
        with pytest.raises(ValueError):
            provider.get_information("192.168.1.1")


# Caso de prueba 5: Respuesta con formato inesperado
def test_get_information_unexpected_format():

    mock_response = MagicMock()
    mock_response.json.return_value = {"unexpected_key": "unexpected_value"}
    mock_response.raise_for_status.return_value = None

    with pytest.raises(ValueError):
        with patch("app.providers.abuse_ip_provider.get", return_value=mock_response):
            provider = AbuseIPProvider()
            provider.get_information("192.168.1.1")
