"""Configuration management for the payment system."""
import os
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv


@dataclass
class Config:
    """Application configuration."""

    api_key: str
    test_mode: bool = False
    debug: bool = False

    def __post_init__(self) -> None:
        """Validate configuration after initialization."""
        if not self.api_key:
            raise ValueError("API_KEY is required")

    @classmethod
    def from_env(cls) -> "Config":
        """Load configuration from environment variables."""
        load_dotenv()
        api_key = os.getenv("API_KEY", "")
        test_mode = os.getenv("TEST_MODE", "false").lower() == "true"
        debug = os.getenv("DEBUG", "false").lower() == "true"

        return cls(api_key=api_key, test_mode=test_mode, debug=debug)

    @classmethod
    def from_dict(cls, config_dict: dict) -> "Config":
        """Create configuration from a dictionary."""
        return cls(
            api_key=config_dict.get("api_key", ""),
            test_mode=config_dict.get("test_mode", False),
            debug=config_dict.get("debug", False),
        )


def get_config() -> Config:
    """Get the application configuration.

    Returns:
        Config: The application configuration loaded from environment.
    """
    return Config.from_env()
