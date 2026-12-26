# Switch config checker

![Tests](https://github.com/djhegney/switch-config-checker/actions/workflows/tests.yml/badge.svg)

Compares a switch config against a YAML baseline and reports anything that has drifted or is insecure.

Status: early development. The parser currently reads the hostname only.

## Setup

Needs Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

## Usage

```bash
python -m config_checker.cli samples/switch-01.cfg samples/baseline.yaml
```

```
switch-01: 2 problems found
- GigabitEthernet0/3: expected VLAN 20, found VLAN 30
- Telnet is enabled
```

## Layout

- `src/config_checker/models.py`: the data a parsed switch holds
- `src/config_checker/parser.py`: turns config text into that data
- `samples/switch-01.cfg`: made-up config with two deliberate faults
- `samples/baseline.yaml`: how that switch should be set up
- `tests/`: pytest tests

## Roadmap

- [x] Parse the hostname
- [x] Parse VLANs
- [x] Parse access ports
- [x] Load the baseline and compare
- [x] Command-line report
- [x] GitHub Actions
- [ ] Pull live configs over SSH from a Containerlab network

All configs in this repo are invented. IP addresses come from the ranges reserved for documentation.
