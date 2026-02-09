from typing import Dict
from ipaddress import IPv4Address

LOAD_BALANCER: Dict[IPv4Address, str] = {
    IPv4Address("200.16.16.170"): "Balanceador 1",
    IPv4Address("200.16.16.171"): "Balanceador 2",
    IPv4Address("200.16.16.174"): "Balanceador 3",
}
