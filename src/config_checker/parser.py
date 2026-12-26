from config_checker.models import SwitchConfig


def parse_config(text: str) -> SwitchConfig:
    """Turn the text of a switch config into a SwitchConfig."""
    config = SwitchConfig()

    for line in text.splitlines():
        if line.startswith("hostname "):
            config.hostname = line.split(maxsplit=1)[1].strip()

        if line.startswith("vlan "):
            vlan_id = int(line.split()[1])

        if line.startswith(" name "):
            name = line.split(maxsplit=1)[1].strip()
            config.vlans[vlan_id] = name

    return config
