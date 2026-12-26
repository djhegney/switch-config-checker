from dataclasses import dataclass, field


@dataclass
class SwitchConfig:
    """The parts of a switch config that the checker cares about."""

    hostname: str = ""
    vlans: dict[int, str] = field(default_factory=dict)
    access_ports: dict[str, int] = field(default_factory=dict)
    telnet_enabled: bool = False
