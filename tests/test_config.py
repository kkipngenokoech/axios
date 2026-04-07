import os
import pytest
from unittest.mock import patch
from src.core.config import Config, config

class TestConfig:
    def test_default_values(self):
        test_config = Config()
        assert test_config.debug is False
        assert test_config.database_url == 'sqlite:///app.db'
        assert test_config.secret_key == 'dev-secret-key'
        assert test_config.port == 8000
        assert test_config.host == '0.0.0.0'
    
    @patch.dict(os.environ, {
        'DEBUG': 'true',
        'DATABASE_URL': 'postgresql://localhost/test',
        'SECRET_KEY': 'test-secret',
        'PORT': '3000',
        'HOST': '127.0.0.1'
    })
    def test_environment_variables(self):
        test_config = Config()
        assert test_config.debug is True
        assert test_config.database_url == 'postgresql://localhost/test'
        assert test_config.secret_key == 'test-secret'
        assert test_config.port == 3000
        assert test_config.host == '127.0.0.1'
    
    def test_get_method(self):
        test_config = Config()
        assert test_config.get('debug') is False
        assert test_config.get('nonexistent') is None
        assert test_config.get('nonexistent', 'default') == 'default'
    
    def test_set_method(self):
        test_config = Config()
        test_config.set('custom_key', 'custom_value')
        assert test_config.get('custom_key') == 'custom_value'
    
    def test_global_config_instance(self):
        assert config is not None
        assert isinstance(config, Config)
