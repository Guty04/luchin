from pydantic import SecretStr, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Configuration(BaseSettings):
    API_KEY_ABUSEIPDB: SecretStr = Field(description="API key for AbuseIPDB")
    API_KEY_CENSYS: SecretStr = Field(description="API key for Censys")
    API_KEY_VIRUSTOTAL: SecretStr = Field(description="API key for VirusTotal")
    API_KEY_WHATCMS: SecretStr = Field(description="API key for WhatCMS")
    API_KEY_WPSCAN: SecretStr = Field(description="API key for WPScan")
    FRONTEND_URL: str = Field(
        description="Frontend URL", default="http://localhost:3000"
    )
    REDIS_HOST: str = Field(description="Redis host")
    REDIS_PORT: int = Field(description="Redis port")
    WAZUH_USER: SecretStr = Field(description="Wazuh API user")
    WAZUH_PASSWORD: SecretStr = Field(description="Wazuh API password")
    WAZUH_DASHBOARD_USER: SecretStr = Field(description="Wazuh Dashboard user")
    WAZUH_DASHBOARD_PASSWORD: SecretStr = Field(description="Wazuh Dashboard password")

    model_config = SettingsConfigDict(validate_default=False, env_file=".env")


settings: Configuration = Configuration()
