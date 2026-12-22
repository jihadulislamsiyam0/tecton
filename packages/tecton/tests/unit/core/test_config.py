"""Unit tests for tecton_core.utils.config"""

from tecton_core.utils.config import TectonConfig, load_config


class TestTectonConfig:
    def test_default_values(self):
        config = TectonConfig()
        assert config.debug is False

    def test_llm_defaults(self):
        config = TectonConfig()
        assert config.llm.proxy_url == "http://localhost:4000"
        assert config.llm.proxy_api_key == "sk-tecton-master"

    def test_env_override(self, monkeypatch):
        monkeypatch.setenv("TECTON_DEBUG", "true")
        config = TectonConfig()
        assert config.debug is True


class TestLoadConfig:
    def test_returns_defaults(self):
        config = load_config()
        assert config.llm.proxy_url == "http://localhost:4000"
