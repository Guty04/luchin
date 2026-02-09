from docx import Document
from docx.shared import RGBColor
from docx.document import Document as DocumentObject
from datetime import datetime
from ipaddress import IPv4Address, IPv4Network

from app.schemas import Case
from app.schemas.internal_host_schema import InternalHost
from app.schemas.external_host_schema import ExternalHost
from app.schemas.dependency_schema import Dependency
from app.schemas.censys_schema import NetworkService, Location, Coordinates
from app.schemas.wazuh_schema import Agent, OsInfo
from app.schemas.virustotal_schema import Vendor, AnalysisResult

# Create complete Case object with 4 internal hosts
dummy_case: Case = Case(
    title="Malware Attack",
    description="A comprehensive security incident involving multiple internal hosts compromised by an external threat actor. The attack was detected on October 1st, 2025, affecting critical infrastructure systems.",
    atacker_host=ExternalHost(
        ip_address="185.220.101.42",
        abuseipdb_confidence_score=95,
        autonomous_system_owner="TorServers.net",
        network=IPv4Network("185.220.101.0/24"),
        hostnames=["tor-exit-42.example.com", "malicious-server.darkweb"],
        is_public=True,
        is_tor=True,
        is_whitelisted=False,
        last_analysis_date=datetime(2025, 10, 1, 14, 30, 0),
        location=Location(
            continent="Europe",
            country="Germany",
            city="Frankfurt",
            province="Hessen",
            postal_code="60311",
            coordinates=Coordinates(latitude=50.1109, longitude=8.6821),
        ),
        network_services=[
            NetworkService(
                port=80,
                protocol="http",
                transport_protocol="tcp",
            ),
            NetworkService(port=443, protocol="https", transport_protocol="tcp"),
        ],
        virustotal_reputation_score=85,
        vendors_detections=[
            Vendor(
                name="Kaspersky",
                analysis=AnalysisResult(category="malicious", result="Trojan.Generic"),
            ),
            Vendor(
                name="Symantec",
                analysis=AnalysisResult(category="malicious", result="Backdoor.Agent"),
            ),
            Vendor(
                name="Microsoft",
                analysis=AnalysisResult(
                    category="suspicious", result="PUA:Win32/Presenoker"
                ),
            ),
        ],
    ),
    atacked_hosts=[
        # Internal Host 1 - Web Server
        InternalHost(
            ip_address=IPv4Address("192.168.1.100"),
            hostname="web-server-01.company.local",
            alias="WebSrv01",
            dependency=Dependency(
                akronym="IT-WEB",
                color="#FF5733",
                name="Web Services",
                network="192.168.1.0/24",
                owners=["admin@company.com", "webmaster@company.com"],
            ),
            network_services=[
                NetworkService(
                    port=80,
                    protocol="http",
                    transport_protocol="tcp",
                ),
                NetworkService(port=443, protocol="https", transport_protocol="tcp"),
                NetworkService(
                    port=22,
                    protocol="ssh",
                    transport_protocol="tcp",
                ),
            ],
            wazuh_agent=Agent(
                id="001",
                group=["web-servers", "production"],
                name="web-server-01",
                os=OsInfo(
                    arch="x86_64",
                    codename="focal",
                    name="Ubuntu",
                    version="20.04.3 LTS",
                ),
            ),
        ),
        # Internal Host 2 - Database Server
        InternalHost(
            ip_address=IPv4Address("192.168.1.200"),
            hostname="db-server-01.company.local",
            alias="DbSrv01",
            dependency=Dependency(
                akronym="IT-DB",
                color="#33C3FF",
                name="Database Services",
                network="192.168.1.0/24",
                owners=["dba@company.com", "admin@company.com"],
            ),
            network_services=[
                NetworkService(
                    port=3306,
                    protocol="mysql",
                    transport_protocol="tcp",
                ),
                NetworkService(
                    port=22,
                    protocol="ssh",
                    transport_protocol="tcp",
                ),
            ],
            wazuh_agent=Agent(
                id="002",
                group=["database-servers", "production"],
                name="db-server-01",
                os=OsInfo(
                    arch="x86_64",
                    codename="focal",
                    name="Ubuntu",
                    version="20.04.3 LTS",
                ),
            ),
        ),
        # Internal Host 3 - File Server
        InternalHost(
            ip_address=IPv4Address("192.168.2.50"),
            hostname="file-server-01.company.local",
            alias="FileSrv01",
            dependency=Dependency(
                akronym="IT-FS",
                color="#33FF57",
                name="File Services",
                network="192.168.2.0/24",
                owners=["storage@company.com", "admin@company.com"],
            ),
            network_services=[
                NetworkService(
                    port=445,
                    protocol="smb",
                    transport_protocol="tcp",
                ),
                NetworkService(
                    port=139,
                    protocol="netbios-ssn",
                    transport_protocol="tcp",
                ),
                NetworkService(
                    port=22,
                    protocol="ssh",
                    transport_protocol="tcp",
                ),
            ],
            wazuh_agent=Agent(
                id="003",
                group=["file-servers", "production"],
                name="file-server-01",
                os=OsInfo(
                    arch="x86_64",
                    codename="jammy",
                    name="Ubuntu",
                    version="22.04.1 LTS",
                ),
            ),
        ),
        # Internal Host 4 - Domain Controller
        InternalHost(
            ip_address=IPv4Address("192.168.1.10"),
            hostname="dc-01.company.local",
            alias="DC01",
            dependency=Dependency(
                akronym="IT-AD",
                color="#FF33F5",
                name="IT Department - Active Directory",
                network="192.168.1.0/24",
                owners=["domain-admin@company.com", "admin@company.com"],
            ),
            network_services=[
                NetworkService(
                    port=389,
                    protocol="ldap",
                    transport_protocol="tcp",
                ),
                NetworkService(
                    port=636,
                    protocol="ldaps",
                    transport_protocol="tcp",
                ),
                NetworkService(
                    port=88,
                    protocol="kerberos",
                    transport_protocol="tcp",
                ),
                NetworkService(
                    port=53,
                    protocol="dns",
                    transport_protocol="tcp",
                ),
            ],
            wazuh_agent=Agent(
                id="004",
                group=["domain-controllers", "critical"],
                name="dc-01",
                os=OsInfo(
                    arch="x86_64",
                    codename="2019",
                    name="Windows Server",
                    version="2019 Standard",
                ),
            ),
        ),
    ],
)

document: DocumentObject = Document()

# Título del reporte
document.add_heading(f"Reporte de: {dummy_case.title}", level=0)

# Sección: Información General
document.add_paragraph(
    f"Fecha del Reporte: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
)
document.add_heading("Informacion General", level=1)
document.add_paragraph(f"Descripción: {dummy_case.description}")

# Sección: Host Atacante
document.add_heading("Host Atacante", level=1)
atacker = dummy_case.atacker_host
document.add_paragraph(f"IP Address: {atacker.ip_address}   Network: {atacker.network}")
document.add_paragraph(
    f"Pa: {atacker.location.country}   Ciudad: {atacker.location.city}   Continent: {atacker.location.continent}"
)


p = document.add_paragraph()
p.add_run("Reputation de la IP segun VirusTotal: ")
score_run = p.add_run(str(atacker.virustotal_reputation_score))

if atacker.virustotal_reputation_score >= 80:
    score_run.font.color.rgb = RGBColor(255, 0, 0)
elif atacker.virustotal_reputation_score >= 50:
    score_run.font.color.rgb = RGBColor(255, 165, 0)
else:
    score_run.font.color.rgb = RGBColor(0, 128, 0)

# Sección: Hosts Atacados
document.add_heading("Hosts Atacados", level=1)
document.add_paragraph(
    "Los siguientes hosts internos fueron identificados como comprometidos durante el incidente:"
)

dependency: str | None = None
for idx, host in enumerate(dummy_case.atacked_hosts, start=1):
    if dependency is None:
        dependency = host.dependency.name
        document.add_paragraph(f"{dependency} - {host.dependency.network}")
        document.add_paragraph(f"{host.ip_address}", style="List Bullet")

    elif dependency == host.dependency.name:
        document.add_paragraph(f"{host.ip_address}", style="List Bullet")

    else:
        dependency = host.dependency.name
        document.add_paragraph(f"{dependency} - {host.dependency.network}")
        document.add_paragraph(f"{host.ip_address}", style="List Bullet")

# Guardar el documento
# document.save("incident_report.docx")
