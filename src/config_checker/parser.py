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
            vlan_name = line.split(maxsplit=1)[1].strip()
            config.vlans[vlan_id] = vlan_name

        if line.startswith("interface "):
            port_name = line.split()[1]

        if line.startswith(" switchport access vlan "):
            access_vlan = int(line.split()[3])
            config.access_ports[port_name] = access_vlan

        if line.startswith(" transport input "):
            if "telnet" in line.split():
                config.telnet_enabled = True

    return config
