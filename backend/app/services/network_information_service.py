from ipaddress import IPv4Network
from re import findall
from requests import get, Response
from typing import List, cast

from pydantic import EmailStr
from bs4 import BeautifulSoup, Tag
from bs4.element import ResultSet


from app.schemas import DependencyWiki

# TODO: agregar campo funcion

class NetworkInformationService:
    """
    A service to scrape and extract network information from PSI.
    """

    def find_emails(self, text: str) -> List[EmailStr]:
        """
        Extract email addresses from a given text.
        """
        email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        emails: List[EmailStr] = findall(email_pattern, text)
        return emails

    def get_network_information(self) -> bytes | None:
        """
        Obtain network information from the specified URL.
        """
        url: str = (
            "https://wiki.psi.unc.edu.ar/index.php?title=Asignaci%C3%B3n_de_Redes"
        )

        response: Response = get(url)

        if response.status_code != 200:
            return None

        return response.content

    def extract_network_information(self, content: bytes) -> List[DependencyWiki]:
        """
        Parse the HTML content and extract dependency information.
        """

        soup: BeautifulSoup = BeautifulSoup(content, "html.parser")

        table: Tag = cast(Tag, soup.find("table"))

        rows: ResultSet[Tag] = cast(ResultSet[Tag], table.find_all("tr"))

        info: List[DependencyWiki] = []

        for row in rows:
            cells: ResultSet[Tag] = cast(ResultSet[Tag], row.find_all("td"))

            if len(cells) < 2:
                continue

            if (
                len(cells) < 5
                or len(cells[4].text) < 3
                or "@" not in cells[4].text
                or len(cells[1].text) < 1
            ):
                continue

            try:
                IPv4Network(cells[0].text)
            except ValueError:
                continue

            emails: List[EmailStr] = self.find_emails(cells[4].text)

            raw_akronym = str(cells[1].text).upper()
            akronym_words = raw_akronym.split()

            clean_akronym = akronym_words[0] if len(akronym_words) > 1 else raw_akronym

            data = DependencyWiki(
                network=cells[0].text,
                original_name=raw_akronym,
                akronym=clean_akronym,
                owner=emails,
            )
            info.append(data)

        return info
