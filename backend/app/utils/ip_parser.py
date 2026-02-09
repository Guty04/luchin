from dns import resolver
from dns.resolver import Answer
from ipaddress import IPv4Address
from typing import List, Set

from logging import Logger, getLogger

logger: Logger = getLogger(__name__)


class IpAddressParser:
    """
    A class to parse and validate IP addresses from input.
    """

    def parse(self, user_input: str) -> Set[IPv4Address]:
        """
        Parse a string containing one or more IP addresses separated by commas, spaces, or new lines,

        Args:
            user_input (str): A string containing one or more IP addresses.

        Returns:
            Set[IPv4Address]: A set of valid IPv4Address objects parsed from the input string.
        """
        ip_addresses: Set[IPv4Address] = set()
        hosts: List[str]

        if "," in user_input:
            hosts = user_input.split(",")

        elif " " in user_input:
            hosts = user_input.split(" ")

        elif "\n" in user_input:
            hosts = user_input.split("\n")

        else:
            hosts = [user_input]

        for host in hosts:
            try:
                ip_address: IPv4Address = IPv4Address(host.strip())
                ip_addresses.add(ip_address)

            except Exception:
                try:
                    dns_answer: Answer = resolver.resolve(host.strip(), "A")
                    ip_address: IPv4Address = IPv4Address(dns_answer[0])  # type: ignore
                    ip_addresses.add(ip_address)

                except Exception:
                    raise ValueError(f"Invalid host: {host}")

        return ip_addresses
