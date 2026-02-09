from ipaddress import IPv4Address
from functools import lru_cache
from json import load
from typing import Any, Dict, List, Set

from fastapi import APIRouter
from fastapi.exceptions import HTTPException

from app.services import (
    HostInformationService,
    ThreatIntelligenceService,
)
from app.providers import (
    AbuseIPProvider,
    CensysProvider,
    VirusTotalProvider,
)
from app.schemas import ExternalHost, Dependency, InternalHost, ResponseSchema
from app.utils import IpAddressParser


router: APIRouter = APIRouter(prefix="/network", tags=["Network"])


@lru_cache
def read_network_file() -> List[Dict[str, Any]]:
    with open("database/network.json", encoding="UTF-8") as file:
        data_file: List[Dict[str, Any]] = load(file)

    return data_file


@router.get(
    "/internal_host/{host}",
    response_model=ResponseSchema,
    response_model_exclude_none=True,
)
async def route_get_host_ip_information(
    host: str,
    wazuh_information: bool = False,
    censys_information: bool = False,
    technologies_information: bool = False,
) -> ResponseSchema:
    data_file: List[Dict[str, Any]] = read_network_file()

    network_data: List[Dependency] = [Dependency(**item) for item in data_file]

    service: HostInformationService = HostInformationService(network_data)
    parser: IpAddressParser = IpAddressParser()

    try:
        ip_addresses: Set[IPv4Address] = parser.parse(host)

        hosts: List[InternalHost] = service.get_hosts_information(
            ip_addresses,
            wazuh_information,
            censys_information,
            technologies_information,
        )
        hosts_founded: int = len(hosts)
        hosts_queried: int = len(ip_addresses)

        response: ResponseSchema = ResponseSchema(
            hosts=hosts,
            hosts_founded=hosts_founded,
            hosts_queried=hosts_queried,
        )

        return response

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e


@router.get("/external_host/{ip_address}", response_model=ExternalHost)
async def route_external_ip_information(ip_address: str) -> ExternalHost:

    abuse_provider: AbuseIPProvider = AbuseIPProvider()
    virustotal_provider: VirusTotalProvider = VirusTotalProvider()
    censys_provider: CensysProvider = CensysProvider()

    service: ThreatIntelligenceService = ThreatIntelligenceService(
        [abuse_provider, virustotal_provider, censys_provider]
    )

    try:
        return service.get_information(ip_address)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e)) from e
