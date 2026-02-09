from dns import reversename, resolver
from dns.resolver import Answer
from dns.name import Name
from dns.exception import DNSException
from ipaddress import IPv4Network, IPv4Address
from logging import getLogger
from typing import List, Optional, Set

from redis import Redis

from app.constants import LOAD_BALANCER
from app.providers import WazuhProvider, CensysProvider, TechnologyProvider
from app.cache import RedisSingleton
from app.schemas import Agent, Dependency, InternalHost, NetworkService, Technology

logger = getLogger(__name__)


class HostInformationService:
    """
    A service to extract and manage network information from PSI.
    """

    def __init__(
        self,
        network_data: List[Dependency],
    ) -> None:
        self.network_data: List[Dependency] = network_data
        self.wazuh_provider: WazuhProvider = WazuhProvider()
        self.censys_provider: CensysProvider = CensysProvider()
        self.technology_provider: TechnologyProvider = TechnologyProvider()

    def get_host_information(
        self,
        ip_address: IPv4Address,
        wazuh_information: bool,
        censys_information: bool,
        technologies_information: bool,
    ) -> InternalHost:
        """
        Extract information for a single IP address.

        Args:
            ip (IPv4Address): The IP address to extract information for.

        Returns:
            Optional[InternalHost]: The extracted host information or None if not found.
        """
        ip_information: Optional[InternalHost] = None
        alias: Optional[str] = None
        wazuh_agent: Optional[Agent] = None
        network_services: Optional[List[NetworkService]] = None
        technologies: Optional[List[Technology]] = None

        for dependency in self.network_data:
            ip_address_str: str = str(ip_address)

            if ip_address in IPv4Network(dependency.network):

                domain_name: str = self.resolve_domain_name(ip_address)

                if ip_address in LOAD_BALANCER.keys():
                    alias = LOAD_BALANCER[ip_address]

                if wazuh_information:
                    try:
                        wazuh_agent = self.wazuh_provider.get_information(
                            ip_address_str
                        )

                    except Exception as error:
                        logger.info(
                            f"No Wazuh agent found for IP: {ip_address}. Error: {error}"
                        )
                if censys_information:
                    try:
                        if ip_address.is_global:
                            network_services = self.censys_provider.get_information(
                                ip_address_str
                            ).network_services

                    except Exception as error:
                        logger.info(
                            f"No Censys information found for IP: {ip_address}. Error: {error}"
                        )

                if network_services is not None and technologies_information:
                    try:
                        technologies = self.technology_provider.get_information(
                            f"http://{domain_name}"
                        )
                    except Exception as error:
                        logger.info(
                            f"No CMS information found for IP: {ip_address}. Error {error}"
                        )

                ip_information = InternalHost(
                    ip_address=ip_address,
                    alias=alias,
                    hostname=domain_name,
                    dependency=dependency,
                    wazuh_agent=wazuh_agent,
                    network_services=network_services,
                    technologies=technologies,
                )

                break

        if ip_information is None:
            raise Exception("IP information not found")

        return ip_information

    def get_hosts_information(
        self,
        ips_addresses: Set[IPv4Address],
        wazuh_information: bool,
        censys_information: bool,
        technologies_information: bool,
    ) -> List[InternalHost]:
        """
        Extract information for a list of IP addresses.

        Args:
            ips_addresses (Set[IPv4Address]): The set of IP addresses to extract information for

        Returns:
            List[InternalHost]: The list of extracted host information
        """
        redis: Redis = RedisSingleton()
        ips_information: List[InternalHost] = []

        for ip_address in ips_addresses:
            try:
                cached_data: Optional[str] = redis.get(str(ip_address))

                if cached_data:
                    ip_information: InternalHost = InternalHost.model_validate_json(
                        cached_data
                    )

                else:
                    ip_information: InternalHost = self.get_host_information(
                        ip_address,
                        wazuh_information,
                        censys_information,
                        technologies_information,
                    )
                    redis.set(
                        str(ip_address), ip_information.model_dump_json(), ex=7200
                    )

                ips_information.append(ip_information)

            except Exception as e:
                logger.error(f"Error extracting information for IP {ip_address}: {e}")
                continue

        if len(ips_information) == 0:
            raise Exception("No IP information found")

        return ips_information

    def resolve_domain_name(self, ip: IPv4Address) -> str:
        """
        Resolve the domain name for a given IP address.

        Args:
            ip (IPv4Address): The IP address to resolve the domain name for.

        Returns:
            str: The resolved domain name or an empty string if not found.
        """
        try:
            reverse_name: Name = reversename.from_address(str(ip))

            dns_answer: Answer = resolver.resolve(reverse_name, "PTR")

            domain_name: str = str(dns_answer[0].target).rstrip(".")  # type: ignore

            return domain_name

        except DNSException:
            logger.warning(f"Could not resolve domain name for IP: {ip}")
            return ""

        except Exception as e:
            logger.error(
                f"Unexpected error occurred while resolving domain name for IP: {ip}. Error: {e}"
            )
            return ""
