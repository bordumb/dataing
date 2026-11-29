"""Start the demo with reviewed knowledge and optional Hindsight search."""

from __future__ import annotations

import base64
import json
import os
import subprocess
from pathlib import Path
from typing import Any

COMPOSE = ["docker", "compose", "-f", "docker-compose.yml", "-f", "demo/docker-compose.demo.yml"]


def learning_mode(config: dict[str, Any]) -> str:
    """Select local, external, or disabled search without exposing credentials."""
    requested = str(config.get("x-demo-learning", "auto")).lower()
    if requested not in {"auto", "0", "1"}:
        raise ValueError("DEMO_LEARNING must be auto, 0, or 1")
    if requested == "0":
        return "disabled"
    services = config["services"]
    url = services["api"]["environment"].get("HINDSIGHT_URL", "")
    if url and url.rstrip("/") != "http://hindsight:8888":
        return "external"
    settings = services["hindsight"]["environment"]
    key = settings.get("HINDSIGHT_API_LLM_API_KEY")
    provider = settings["HINDSIGHT_API_LLM_PROVIDER"]
    # The Anthropic fallback cannot authenticate other providers.
    explicit_key = config.get("x-demo-hindsight-key")
    configured = bool(key and (provider == "anthropic" or explicit_key))
    if configured:
        return "local"
    if requested == "1" or url:
        raise ValueError("Set HINDSIGHT_LLM_API_KEY (or ANTHROPIC_API_KEY for Anthropic)")
    return "disabled"


def demo_secrets(settings: dict[str, str], path: Path) -> dict[str, str]:
    """Persist generated demo signing/encryption keys across restarts."""
    saved = json.loads(path.read_text()) if path.exists() else {}
    for key in ("DATADR_ENCRYPTION_KEY", "JWT_SECRET_KEY"):
        if settings.get(key):
            continue
        if not saved.get(key):
            saved[key] = base64.urlsafe_b64encode(os.urandom(32)).decode()
        settings[key] = saved[key]
    if saved:
        # Create with restricted permissions before writing any secret bytes.
        descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(descriptor, "w") as output:
            json.dump(saved, output)
    return settings


def main() -> None:
    """Build, migrate, seed, and wait for the demo's serving processes."""
    os.chdir(Path(__file__).resolve().parent.parent)
    environment = dict(os.environ)
    raw = subprocess.check_output([*COMPOSE, "--profile", "learning", "config", "--format", "json"])
    config = json.loads(raw)
    mode = learning_mode(config)
    app_settings = config["services"]["api"]["environment"]
    secrets = demo_secrets(dict(app_settings), Path(".env.demo-secrets"))
    environment.update({key: secrets[key] for key in ("JWT_SECRET_KEY", "DATADR_ENCRYPTION_KEY")})
    compose = list(COMPOSE)
    if mode == "local":
        environment["HINDSIGHT_URL"] = "http://hindsight:8888"
        compose += ["--profile", "learning"]
    elif mode == "disabled":
        environment["HINDSIGHT_URL"] = ""
    print(f"Starting demo (Hindsight search: {mode})...", flush=True)
    subprocess.run(
        [*compose, "up", "-d", "--build", "--force-recreate", "db-migrate", "demo-seed"],
        env=environment,
        check=True,
    )
    subprocess.run(
        [*compose, "up", "-d", "--build", "--wait", "--wait-timeout", "240"],
        env=environment,
        check=True,
    )
    print("\nDataing Demo Ready!\n")
    print("Frontend: http://localhost:3000\nKnowledge: http://localhost:3000/knowledge")
    print("API Docs: http://localhost:8000/docs\nTemporal UI: http://localhost:8233")
    print("\nLogin: demo@dataing.io / demo123456")
    print("Organization: 00000000-0000-0000-0000-000000000001")
    print("\nE-Commerce Demo is connected. Open orders → Knowledge, or review the proposed lesson.")
    print("Search updates are delivered in the background; review status appears in Knowledge.")


if __name__ == "__main__":
    main()
