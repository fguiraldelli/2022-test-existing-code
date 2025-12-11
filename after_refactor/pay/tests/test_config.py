"""Tests for the configuration module."""
import os
from unittest.mock import patch

import pytest

from pay.config import Config, get_config


class TestConfig:
    """Test the Config class."""

    def test_config_initialization(self):
        """Test that config can be initialized with valid values."""
        config = Config(api_key="test-key-123")
        assert config.api_key == "test-key-123"
        assert config.test_mode is False
        assert config.debug is False

    def test_config_with_all_fields(self):
        """Test config initialization with all fields."""
        config = Config(api_key="test-key-123", test_mode=True, debug=True)
        assert config.api_key == "test-key-123"
        assert config.test_mode is True
        assert config.debug is True

    def test_config_requires_api_key(self):
        """Test that config raises error when api_key is empty."""
        with pytest.raises(ValueError, match="API_KEY is required"):
            Config(api_key="")

    def test_config_from_dict(self):
        """Test creating config from dictionary."""
        config_dict = {
            "api_key": "dict-key-123",
            "test_mode": True,
            "debug": False,
        }
        config = Config.from_dict(config_dict)
        assert config.api_key == "dict-key-123"
        assert config.test_mode is True
        assert config.debug is False

    def test_config_from_dict_with_defaults(self):
        """Test creating config from dictionary with missing fields."""
        config_dict = {"api_key": "dict-key-123"}
        config = Config.from_dict(config_dict)
        assert config.api_key == "dict-key-123"
        assert config.test_mode is False
        assert config.debug is False

    @patch.dict(
        os.environ,
        {
            "API_KEY": "env-key-123",
            "TEST_MODE": "true",
            "DEBUG": "false",
        },
    )
    def test_config_from_env(self):
        """Test loading config from environment variables."""
        config = Config.from_env()
        assert config.api_key == "env-key-123"
        assert config.test_mode is True
        assert config.debug is False

    @patch.dict(os.environ, {"API_KEY": "env-key-123"})
    def test_config_from_env_with_defaults(self):
        """Test loading config from environment with default values."""
        config = Config.from_env()
        assert config.api_key == "env-key-123"
        assert config.test_mode is False
        assert config.debug is False

    @patch.dict(os.environ, {"API_KEY": "env-key-456", "DEBUG": "TRUE"})
    def test_config_from_env_case_insensitive(self):
        """Test that boolean env vars are case insensitive."""
        config = Config.from_env()
        assert config.debug is True

    @patch.dict(os.environ, {"API_KEY": "env-key-789"})
    def test_get_config(self):
        """Test the get_config helper function."""
        config = get_config()
        assert config.api_key == "env-key-789"
        assert isinstance(config, Config)
