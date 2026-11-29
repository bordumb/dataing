"""Checks for demo startup configuration and stable local secrets."""

from copy import deepcopy
from pathlib import Path

import pytest
from demo.start import demo_secrets, learning_mode


@pytest.fixture
def config() -> dict:
    """Return resolved Compose settings with a demo Anthropic key."""
    return {
        "x-demo-learning": "auto",
        "x-demo-hindsight-key": "",
        "services": {
            "api": {"environment": {"HINDSIGHT_URL": ""}},
            "hindsight": {
                "environment": {
                    "HINDSIGHT_API_LLM_PROVIDER": "anthropic",
                    "HINDSIGHT_API_LLM_API_KEY": "demo-test-key",
                }
            },
        },
    }


def test_learning_modes(config: dict) -> None:
    """Existing keys enable local search; external and disabled modes take precedence."""
    assert learning_mode(config) == "local"
    config["services"]["api"]["environment"]["HINDSIGHT_URL"] = "https://memory.example"
    assert learning_mode(config) == "external"
    config["x-demo-learning"] = "0"
    assert learning_mode(config) == "disabled"


def test_missing_and_wrong_provider_keys(config: dict) -> None:
    """Do not enable an extraction provider with an incompatible fallback key."""
    config["services"]["hindsight"]["environment"]["HINDSIGHT_API_LLM_PROVIDER"] = "openai"
    assert learning_mode(config) == "disabled"
    config["x-demo-hindsight-key"] = "explicit-test-key"
    assert learning_mode(config) == "local"
    config["services"]["hindsight"]["environment"]["HINDSIGHT_API_LLM_API_KEY"] = ""
    assert learning_mode(config) == "disabled"
    config["x-demo-learning"] = "1"
    with pytest.raises(ValueError, match="Set HINDSIGHT_LLM_API_KEY"):
        learning_mode(config)


def test_generated_secrets_survive_restarts(tmp_path: Path) -> None:
    """Generate shared keys once, keep supplied keys, and use a private file."""
    path = tmp_path / ".env.demo-secrets"
    generated = demo_secrets({}, path)
    assert demo_secrets({}, path) == generated
    assert path.stat().st_mode & 0o777 == 0o600
    configured = deepcopy(generated)
    configured["JWT_SECRET_KEY"] = "configured-signing-key-that-is-long-enough"
    assert demo_secrets(configured, path)["JWT_SECRET_KEY"] == configured["JWT_SECRET_KEY"]
