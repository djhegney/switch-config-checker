from pathlib import Path

from config_checker.parser import parse_config

SAMPLE = Path(__file__).parent.parent / "samples" / "switch-01.cfg"


def test_parses_hostname():
    config = parse_config(SAMPLE.read_text())

    assert config.hostname == "switch-01"


def test_parses_vlans():
    config = parse_config(SAMPLE.read_text())

    assert config.vlans == {10: "STAFF", 20: "CCTV", 30: "GUEST-WIFI"}
