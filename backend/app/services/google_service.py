from typing import cast

from googleapiclient.discovery import Resource
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

from app.constants import SCOPES
from app.schemas import Case


class GoogleService:
    """A service to interact with Google APIs."""

    def __init__(self):
        self.flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json",
            SCOPES,
        )
        self.credentials: Credentials = self.flow.run_local_server(port=0)

    def _get_google_drive(self) -> Resource:
        google_drive: Resource = cast(
            Resource, build("drive", "v3", credentials=self.credentials)
        )
        return google_drive

    def _get_google_docs(self) -> Resource:
        google_docs: Resource = cast(
            Resource, build("docs", "v1", credentials=self.credentials)
        )
        return google_docs

    def upload_report(self, report: Case) -> None:
        pass
