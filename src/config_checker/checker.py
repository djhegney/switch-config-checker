from pathlib import Path

import yaml

from config_checker.models import SwitchConfig


def load_baseline(path: Path) -> dict:
    """Read the baseline YAML file into a dictionary."""
    return yaml.safe_load(path.read_text())


def check_config(config: SwitchConfig, baseline: dict) -> list[str]:
    """Return a list of problems. An empty list means the switch is fine."""
    problems = []

    for port, expected in baseline["access_ports"].items():
        found = config.access_ports.get(port)
        if found != expected:
            problems.append(f"{port}: expected VLAN {expected}, found VLAN {found}")
    
    if config.telnet_enabled and not baseline["security"]["telnet_allowed"]:
        problems.append("Telnet is enabled")

    return problems