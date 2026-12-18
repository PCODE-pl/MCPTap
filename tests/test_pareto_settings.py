"""Tests for Pareto provider configuration and isolated provider credentials."""

import os
import sys
from unittest.mock import patch

import pytest  # type: ignore

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcptap.settings import (  # noqa: E402
    _build_settings,
    _load_env_files,
    get_provider_api_key,
)


def test_build_settings_reads_global_pareto_provider(monkeypatch):
    monkeypatch.setenv("MCPTAP_PARETO_PROVIDER", "openrouter")

    assert _build_settings().pareto_provider == "openrouter"


def test_get_provider_api_key_reads_requested_provider_env_file(tmp_path, monkeypatch):
    config_dir = tmp_path / "mcptap"
    config_dir.mkdir()
    (config_dir / "openrouter.env").write_text("MCPTAP_API_KEY=openrouter-token\n")
    (config_dir / "requesty.env").write_text("MCPTAP_API_KEY=requesty-token\n")
    monkeypatch.setenv("MCPTAP_API_KEY", "active-upstream-token")

    with patch("mcptap.settings.CONFIG_DIR", config_dir):
        assert get_provider_api_key("openrouter") == "openrouter-token"
        assert get_provider_api_key("requesty") == "requesty-token"


def test_nano_gpt_provider_loads_settings_and_credentials(tmp_path, monkeypatch):
    config_dir = tmp_path / "mcptap"
    config_dir.mkdir()
    (config_dir / "proxy.env").write_text(
        "MCPTAP_UPSTREAM_PROVIDER= NANO-GPT \nMCPTAP_LISTEN_HOST=127.0.0.1\nMCPTAP_LISTEN_PORT=8787\n"
    )
    (config_dir / "nano-gpt.env").write_text(
        "MCPTAP_API_KEY=sk-nano-test\nMCPTAP_MODEL=openai/gpt-5.6-sol\nMCPTAP_PLAN_MODE_MODEL=openai/gpt-5.6-sol\n"
    )
    for key in (
        "MCPTAP_API_KEY",
        "MCPTAP_MODEL",
        "MCPTAP_PLAN_MODE_MODEL",
        "MCPTAP_UPSTREAM_PROVIDER",
        "MCPTAP_USE_CHAT_COMPLETIONS",
    ):
        monkeypatch.delenv(key, raising=False)

    with patch("mcptap.settings.CONFIG_DIR", config_dir):
        _load_env_files()
        settings = _build_settings()
        assert settings.upstream_provider == "nano-gpt"
        assert settings.upstream_base_url == "https://nano-gpt.com/api/v1"
        assert settings.provider_env_file == "nano-gpt.env"
        assert settings.api_key == "sk-nano-test"
        assert get_provider_api_key("NANO-GPT") == "sk-nano-test"


def test_llmtr_provider_loads_settings_and_credentials(tmp_path, monkeypatch):
    config_dir = tmp_path / "mcptap"
    config_dir.mkdir()
    (config_dir / "proxy.env").write_text(
        "MCPTAP_UPSTREAM_PROVIDER= LLMTR \nMCPTAP_LISTEN_HOST=127.0.0.1\nMCPTAP_LISTEN_PORT=8787\n"
    )
    (config_dir / "llmtr.env").write_text(
        "MCPTAP_API_KEY=llmtr-test\nMCPTAP_MODEL=zai/glm-5.2\nMCPTAP_PLAN_MODE_MODEL=zai/glm-5.2\n"
        "MCPTAP_USE_CHAT_COMPLETIONS=true\n"
    )
    for key in (
        "MCPTAP_API_KEY",
        "MCPTAP_MODEL",
        "MCPTAP_PLAN_MODE_MODEL",
        "MCPTAP_UPSTREAM_PROVIDER",
        "MCPTAP_USE_CHAT_COMPLETIONS",
    ):
        monkeypatch.delenv(key, raising=False)

    with patch("mcptap.settings.CONFIG_DIR", config_dir):
        _load_env_files()
        settings = _build_settings()
        assert settings.upstream_provider == "llmtr"
        assert settings.upstream_base_url == "https://llmtr.com/v1"
        assert settings.provider_env_file == "llmtr.env"
        assert settings.api_key == "llmtr-test"
        assert settings.use_chat_completions is True
        assert get_provider_api_key("LLMTR") == "llmtr-test"


def test_orcarouter_provider_loads_settings_and_credentials(tmp_path, monkeypatch):
    config_dir = tmp_path / "mcptap"
    config_dir.mkdir()
    (config_dir / "proxy.env").write_text(
        "MCPTAP_UPSTREAM_PROVIDER= ORCAROUTER \nMCPTAP_LISTEN_HOST=127.0.0.1\nMCPTAP_LISTEN_PORT=8787\n"
    )
    (config_dir / "orcarouter.env").write_text(
        "MCPTAP_API_KEY=orcarouter-test\nMCPTAP_MODEL=zai/glm-5.2\nMCPTAP_PLAN_MODE_MODEL=zai/glm-5.2\n"
        "MCPTAP_USE_CHAT_COMPLETIONS=false\n"
    )
    for key in (
        "MCPTAP_API_KEY",
        "MCPTAP_MODEL",
        "MCPTAP_PLAN_MODE_MODEL",
        "MCPTAP_UPSTREAM_PROVIDER",
        "MCPTAP_USE_CHAT_COMPLETIONS",
    ):
        monkeypatch.delenv(key, raising=False)

    with patch("mcptap.settings.CONFIG_DIR", config_dir):
        _load_env_files()
        settings = _build_settings()
        assert settings.upstream_provider == "orcarouter"
        assert settings.upstream_base_url == "https://api.orcarouter.ai/v1"
        assert settings.provider_env_file == "orcarouter.env"
        assert settings.api_key == "orcarouter-test"
        assert settings.use_chat_completions is False
        assert get_provider_api_key("ORCAROUTER") == "orcarouter-test"


def test_aihubmix_provider_loads_settings_and_credentials(tmp_path, monkeypatch):
    config_dir = tmp_path / "mcptap"
    config_dir.mkdir()
    (config_dir / "proxy.env").write_text(
        "MCPTAP_UPSTREAM_PROVIDER= AIHUBMIX \nMCPTAP_LISTEN_HOST=127.0.0.1\nMCPTAP_LISTEN_PORT=8787\n"
    )
    (config_dir / "aihubmix.env").write_text(
        "MCPTAP_API_KEY=aihubmix-test\nMCPTAP_MODEL=zai/glm-5.2\nMCPTAP_PLAN_MODE_MODEL=zai/glm-5.2\n"
        "MCPTAP_USE_CHAT_COMPLETIONS=false\n"
    )
    for key in (
        "MCPTAP_API_KEY",
        "MCPTAP_MODEL",
        "MCPTAP_PLAN_MODE_MODEL",
        "MCPTAP_UPSTREAM_PROVIDER",
        "MCPTAP_USE_CHAT_COMPLETIONS",
    ):
        monkeypatch.delenv(key, raising=False)

    with patch("mcptap.settings.CONFIG_DIR", config_dir):
        _load_env_files()
        settings = _build_settings()
        assert settings.upstream_provider == "aihubmix"
        assert settings.upstream_base_url == "https://aihubmix.com/v1"
        assert settings.provider_env_file == "aihubmix.env"
        assert settings.api_key == "aihubmix-test"
        assert settings.use_chat_completions is False
        assert get_provider_api_key("AIHUBMIX") == "aihubmix-test"


def test_tokenrouter_provider_loads_settings_and_credentials(tmp_path, monkeypatch):
    config_dir = tmp_path / "mcptap"
    config_dir.mkdir()
    (config_dir / "proxy.env").write_text(
        "MCPTAP_UPSTREAM_PROVIDER= TOKENROUTER \nMCPTAP_LISTEN_HOST=127.0.0.1\nMCPTAP_LISTEN_PORT=8787\n"
    )
    (config_dir / "tokenrouter.env").write_text(
        "MCPTAP_API_KEY=tokenrouter-test\nMCPTAP_MODEL=zai/glm-5.2\nMCPTAP_PLAN_MODE_MODEL=zai/glm-5.2\n"
        "MCPTAP_USE_CHAT_COMPLETIONS=false\n"
    )
    for key in (
        "MCPTAP_API_KEY",
        "MCPTAP_MODEL",
        "MCPTAP_PLAN_MODE_MODEL",
        "MCPTAP_UPSTREAM_PROVIDER",
        "MCPTAP_USE_CHAT_COMPLETIONS",
    ):
        monkeypatch.delenv(key, raising=False)

    with patch("mcptap.settings.CONFIG_DIR", config_dir):
        _load_env_files()
        settings = _build_settings()
        assert settings.upstream_provider == "tokenrouter"
        assert settings.upstream_base_url == "https://api.tokenrouter.com/v1"
        assert settings.provider_env_file == "tokenrouter.env"
        assert settings.api_key == "tokenrouter-test"
        assert settings.use_chat_completions is False
        assert get_provider_api_key("TOKENROUTER") == "tokenrouter-test"


@pytest.mark.parametrize(
    ("provider_upper", "env_file", "base_url"),
    [
        ("INFERX", "inferx.env", "https://model.inferx.net/endpoints/v1"),
        ("KILO", "kilo.env", "https://api.kilo.ai/api/gateway"),
        ("PENDRA", "pendra.env", "https://api.pendra.ai/api/v1"),
        ("VERCEL", "vercel.env", "https://ai-gateway.vercel.sh/v1"),
        ("ZENMUX", "zenmux.env", "https://zenmux.ai/api/v1"),
    ],
)
def test_gateway_provider_loads_settings_and_credentials(provider_upper, env_file, base_url, tmp_path, monkeypatch):
    provider = provider_upper.lower()
    config_dir = tmp_path / "mcptap"
    config_dir.mkdir()
    (config_dir / "proxy.env").write_text(
        f"MCPTAP_UPSTREAM_PROVIDER= {provider_upper} \nMCPTAP_LISTEN_HOST=127.0.0.1\nMCPTAP_LISTEN_PORT=8787\n"
    )
    (config_dir / env_file).write_text(
        "MCPTAP_API_KEY=gateway-test\nMCPTAP_MODEL=zai/glm-5.2\nMCPTAP_PLAN_MODE_MODEL=zai/glm-5.2\n"
        "MCPTAP_USE_CHAT_COMPLETIONS=false\n"
    )
    for key in (
        "MCPTAP_API_KEY",
        "MCPTAP_MODEL",
        "MCPTAP_PLAN_MODE_MODEL",
        "MCPTAP_UPSTREAM_PROVIDER",
        "MCPTAP_USE_CHAT_COMPLETIONS",
    ):
        monkeypatch.delenv(key, raising=False)

    with patch("mcptap.settings.CONFIG_DIR", config_dir):
        _load_env_files()
        settings = _build_settings()
        assert settings.upstream_provider == provider
        assert settings.upstream_base_url == base_url
        assert settings.provider_env_file == env_file
        assert settings.api_key == "gateway-test"
        assert settings.use_chat_completions is False
        assert get_provider_api_key(provider_upper) == "gateway-test"


def test_get_provider_api_key_rejects_unknown_provider():
    with pytest.raises(ValueError, match="Unsupported provider"):
        get_provider_api_key("unknown")


def test_chat_completions_mode_defaults_to_disabled(monkeypatch):
    monkeypatch.delenv("MCPTAP_USE_CHAT_COMPLETIONS", raising=False)

    assert _build_settings().use_chat_completions is False


def test_requesty_responses_suffix_defaults_to_disabled(monkeypatch):
    monkeypatch.setenv("MCPTAP_UPSTREAM_PROVIDER", "requesty")
    monkeypatch.setenv("MCPTAP_API_KEY", "requesty-test")
    monkeypatch.setenv("MCPTAP_MODEL", "openai/gpt-5.6")
    monkeypatch.setenv("MCPTAP_PLAN_MODE_MODEL", "openai/gpt-5.6")
    monkeypatch.delenv("MCPTAP_REQUESTY_ADD_RESPONSES_SUFFIX", raising=False)

    settings = _build_settings()

    assert settings.requesty_add_responses_suffix is False
    assert settings.model == "openai/gpt-5.6"
    assert settings.plan_mode_model == "openai/gpt-5.6"


def test_requesty_responses_suffix_can_be_enabled(monkeypatch):
    monkeypatch.setenv("MCPTAP_UPSTREAM_PROVIDER", "requesty")
    monkeypatch.setenv("MCPTAP_API_KEY", "requesty-test")
    monkeypatch.setenv("MCPTAP_MODEL", "openai/gpt-5.6:floor")
    monkeypatch.setenv("MCPTAP_PLAN_MODE_MODEL", "openai/gpt-5.6:floor")
    monkeypatch.setenv("MCPTAP_REQUESTY_ADD_RESPONSES_SUFFIX", "true")

    settings = _build_settings()

    assert settings.requesty_add_responses_suffix is True
    assert settings.model == "openai-responses/gpt-5.6:floor"
    assert settings.plan_mode_model == "openai-responses/gpt-5.6:floor"


def test_requesty_preserves_model_tier_suffixes(monkeypatch):
    monkeypatch.setenv("MCPTAP_UPSTREAM_PROVIDER", "requesty")
    monkeypatch.setenv("MCPTAP_API_KEY", "requesty-test")
    monkeypatch.setenv("MCPTAP_MODEL", "openai/gpt-6-luna:flex")
    monkeypatch.setenv("MCPTAP_PLAN_MODE_MODEL", "openai/gpt-6-luna:flex")
    monkeypatch.delenv("MCPTAP_REQUESTY_ADD_RESPONSES_SUFFIX", raising=False)

    settings = _build_settings()

    assert settings.model == "openai/gpt-6-luna:flex"
    assert settings.plan_mode_model == "openai/gpt-6-luna:flex"
