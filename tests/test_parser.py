from pathlib import Path

from config_checker.parser import parse_config

SAMPLE = Path(__file__).parent.parent / "samples" / "switch-01.cfg"


def test_parses_hostname():
    config = parse_config(SAMPLE.read_text())

    assert config.hostname == "switch-01"


def test_parses_vlans():
    config = parse_config(SAMPLE.read_text())

    assert config.vlans == {10: "STAFF", 20: "CCTV", 30: "GUEST-WIFI"}


def test_parses_access_ports():
    config = parse_config(SAMPLE.read_text())

    assert config.access_ports == {
        "GigabitEthernet0/1": 10,
        "GigabitEthernet0/2": 20,
        "GigabitEthernet0/3": 30,
    }


def test_detects_telnet():
    config = parse_config(SAMPLE.read_text())

    assert config.telnet_enabled is True


def test_ssh_only_is_not_telnet():
    config = parse_config("line vty 0 4\n transport input ssh\n")

    assert config.telnet_enabled is False