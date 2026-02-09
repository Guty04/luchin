from app.utils import IpAddressParser
from ipaddress import IPv4Address
from typing import Set

parser_instance = IpAddressParser()


# Caso de prueba 1: Entrada válida con una sola IP
def test_valid_ip():

    ip_address: str = "192.168.1.1"

    expected_output: Set[IPv4Address] = {IPv4Address("192.168.1.1")}

    assert parser_instance.parse(ip_address) == expected_output


# Caso de prueba 2: Entrada válida con múltiples IPs separadas por comas
def test_valid_ips():

    ip_addresses: str = "192.168.1.1, 10.0.0.1"

    expected_output: Set[IPv4Address] = {
        IPv4Address("192.168.1.1"),
        IPv4Address("10.0.0.1"),
    }

    assert parser_instance.parse(ip_addresses) == expected_output


# Caso de prueba 3: Entrada con espacios adicionales
def test_ip_extractor_info_3():

    ip_addresses: str = " 192.168.1.1 , 10.0.0.1 "

    expected_output: Set[IPv4Address] = {
        IPv4Address("192.168.1.1"),
        IPv4Address("10.0.0.1"),
    }

    assert parser_instance.parse(ip_addresses) == expected_output


# Caso de prueba 4: Entrada con una IP no válida
def test_invalid_ip_4():

    ip_address: str = "invalid_ip"

    expected_output: Set[IPv4Address] = set()

    assert parser_instance.parse(ip_address) == expected_output


# Caso de prueba 5: Entrada con una mezcla de IPs válidas y no válidas
def test_valid_and_invalid_ip():

    ip_addresses: str = "192.168.1.1, invalid_ip, 10.0.0.1"

    expected_output: Set[IPv4Address] = {
        IPv4Address("192.168.1.1"),
        IPv4Address("10.0.0.1"),
    }

    assert parser_instance.parse(ip_addresses) == expected_output


# Caso de prueba 6: Entrada vacía
def test_empty_input():

    ip_addresses: str = ""

    expected_output: Set[IPv4Address] = set()

    assert parser_instance.parse(ip_addresses) == expected_output


# Caso de prueba 7: Entrada con solo comas
def test_only_commas():

    ip_addresses: str = ",,,"

    expected_output: Set[IPv4Address] = set()

    assert parser_instance.parse(ip_addresses) == expected_output


# Caso de prueba 8: Entrada con IPs en diferentes formatos
def test_ips_in_different_formats():

    ip_addresses: str = "192.168.1.1, 10.0.0.1, 172.16.0.1"

    expected_output: Set[IPv4Address] = {
        IPv4Address("192.168.1.1"),
        IPv4Address("10.0.0.1"),
        IPv4Address("172.16.0.1"),
    }

    assert parser_instance.parse(ip_addresses) == expected_output


# Caso de prueba 9: Entrada con IPs repetidas
def test_ips_repeated():

    ip_addresses: str = "192.168.1.1, 10.0.0.1, 192.168.1.1"

    expected_output: Set[IPv4Address] = {
        IPv4Address("192.168.1.1"),
        IPv4Address("10.0.0.1"),
    }

    assert parser_instance.parse(ip_addresses) == expected_output


# Caso de prueba 10: Entrada con IPs y espacios irregulares
def test_ips_with_irregular_spaces():

    ip_addresses: str = " 192.168.1.1 , 10.0.0.1 "

    expected_output: Set[IPv4Address] = {
        IPv4Address("192.168.1.1"),
        IPv4Address("10.0.0.1"),
    }

    assert parser_instance.parse(ip_addresses) == expected_output
