from datetime import datetime
from ipaddress import IPv4Network
from typing import Dict, List

from pydantic import BaseModel, Field, computed_field


class AnalysisResult(BaseModel):
    category: str = Field(description="Category of the analysis result")
    result: str = Field(description="Result of the analysis")


class Vendor(BaseModel):
    name: str = Field(description="Name of the vendor")
    analysis: AnalysisResult = Field(description="Analysis result from the vendor")


class VirusTotal(BaseModel):
    network: IPv4Network = Field(description="Network information")
    autonomous_system_owner: str = Field(
        description="Owner of the autonomous system", alias="as_owner"
    )
    virustotal_reputation_score: int = Field(
        description="Reputation score", alias="reputation"
    )
    last_analysis_results: Dict[str, Dict[str, str]] = Field(
        description="Last analysis results", exclude=True
    )
    last_analysis_date: datetime = Field(description="Date of the last analysis")

    @computed_field
    @property
    def vendors_detections(self) -> List[Vendor]:
        """
        Extracts and returns a list of vendors that have detected threats associated with the IP address.
        """
        vendor_detections: List[Vendor] = []

        for name, analysis in self.last_analysis_results.items():
            if analysis["result"] not in ["unrated", "clean"]:
                vendor_detections.append(
                    Vendor(name=name, analysis=AnalysisResult(**analysis))
                )

        return vendor_detections
