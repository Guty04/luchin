from ipaddress import IPv4Address
from typing import Any, Dict, List
from logging import Logger, getLogger

from pydantic import BaseModel

from app.providers import ThreatIntelligenceProvider
from app.schemas import ExternalHost

from docx import Document
from docx.document import Document as DocumentObject

logger: Logger = getLogger(__name__)


class ThreatIntelligenceService:
    """
    A service to aggregate threat intelligence data from multiple providers.
    """

    def __init__(self, information_providers: List[ThreatIntelligenceProvider]) -> None:
        """
        Initialize the ThreatIntelligence with a list of providers.
        """
        self.information_providers: List[ThreatIntelligenceProvider] = (
            information_providers
        )

    def get_information(self, ip_address: str) -> ExternalHost:
        """
        Retrieve aggregated threat intelligence information for a specific IP address.
        """
        aggregated_data: Dict[str, Any] = {}
        successful_providers: int = 0

        if IPv4Address(ip_address).is_private:
            raise ValueError("The provided IP address is private.")

        for information_provider in self.information_providers:
            try:
                information: BaseModel = information_provider.get_information(
                    ip_address
                )

                if information:
                    aggregated_data.update(information.model_dump(exclude_unset=True))
                    successful_providers += 1

            except Exception as e:
                logger.warning(
                    f"Provider {information_provider.__class__.__name__} failed: {e}"
                )
                continue

        if successful_providers == 0:
            logger.error(f"All providers failed for IP: {ip_address}")
            raise Exception("All providers failed to retrieve information")

        try:
            return ExternalHost(ip_address=ip_address, **aggregated_data)

        except Exception as e:
            logger.error(f"Failed to create ExternalHost model: {e}")
            raise Exception("Failed to create ExternalHost model") from e

    def create_report(self, ip_address: str):

        host_result: ExternalHost = self.get_information(ip_address)

        document: DocumentObject = Document()

        # Título del reporte
        document.add_heading(f"Reporte del Host: {host_result.ip_address}", level=0)

        # Sección: Información general
        document.add_heading("Información General", level=1)
        general_table = document.add_table(rows=0, cols=2)
        general_table.style = "Light List"

        general_info = [
            ("IP Address", host_result.ip_address),
            ("Is Public", str(host_result.is_public)),
            ("Is Tor Exit Node", str(host_result.is_tor)),
            ("Is Whitelisted", str(host_result.is_whitelisted)),
            (
                "Last Analysis Date",
                host_result.last_analysis_date.strftime("%Y-%m-%d %H:%M:%S"),
            ),
            ("AbuseIPDB Confidence Score", str(host_result.abuseipdb_confidence_score)),
            (
                "VirusTotal Reputation Score",
                str(host_result.virustotal_reputation_score),
            ),
            ("Autonomous System Owner", host_result.autonomous_system_owner),
            ("Network", str(host_result.network)),
            (
                "Location",
                (
                    f"{host_result.location.city}, {host_result.location.country}"
                    if host_result.location
                    else "N/A"
                ),
            ),
        ]

        for key, value in general_info:
            row = general_table.add_row().cells
            row[0].text = key
            row[1].text = value

        # Sección: Hostnames
        document.add_heading("Hostnames", level=1)
        if host_result.hostnames:
            for hn in host_result.hostnames:
                document.add_paragraph(hn, style="List Bullet")
        else:
            document.add_paragraph("No hostnames detected.")

        # Sección: Network Services
        document.add_heading("Network Services", level=1)
        if host_result.network_services:
            service_table = document.add_table(rows=0, cols=3)
            service_table.style = "Light List"
            for svc in host_result.network_services:
                row = service_table.add_row().cells
                row[0].text = str(svc.port)
                row[1].text = svc.protocol
        else:
            document.add_paragraph("No network services detected.")

        # Sección: Vendor Detections
        document.add_heading("Vendor Detections", level=1)
        if host_result.vendors_detections:
            vendor_table = document.add_table(rows=0, cols=3)
            vendor_table.style = "Light List"
            for v in host_result.vendors_detections:
                row = vendor_table.add_row().cells
                row[0].text = v.name
                row[1].text = v.analysis.category
                row[2].text = v.analysis.result
        else:
            document.add_paragraph("No vendor detections.")

        # Guardar el documento
        document.save("database/report.docx")
