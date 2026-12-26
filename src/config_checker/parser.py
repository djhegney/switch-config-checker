from config_checker.models import SwitchConfig


def parse_config(text: str) -> SwitchConfig:
    """Turn the text of a switch config into a SwitchConfig."""
    config = SwitchConfig()

    for line in text.splitlines():
        if line.startswith("hostname "):
            config.hostname = line.split(maxsplit=1)[1].strip()

        # TODO: fill in config.vlans, mapping each VLAN ID to its name.

    return config
