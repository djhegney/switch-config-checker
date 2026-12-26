from pathlib import Path

from config_checker.models import SwitchConfig
from config_checker.checker import check_config, load_baseline
from config_checker.parser import parse_config

SAMPLES = Path(__file__).parent.parent / "samples"


def test_finds_both_faults():
    config = parse_config((SAMPLES / "switch-01.cfg").read_text())
    baseline = load_baseline(SAMPLES / "baseline.yaml")

    assert check_config(config, baseline) == [
        "GigabitEthernet0/3: expected VLAN 20, found VLAN 30",
        "Telnet is enabled",
    ]


def test_allows_telnet_when_baseline_does():
    config = SwitchConfig(telnet_enabled=True)
    baseline = {"access_ports": {}, "security": {"telnet_allowed": True}}

    assert check_config(config, baseline) == []