import argparse
import sys
from pathlib import Path

from config_checker.checker import check_config, load_baseline
from config_checker.parser import parse_config


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a switch config against a baseline.")
    parser.add_argument("config", type=Path)
    parser.add_argument("baseline", type=Path)
    args = parser.parse_args()

    config = parse_config(args.config.read_text())
    problems = check_config(config, load_baseline(args.baseline))

    if problems:
        print(f"{config.hostname}: {len(problems)} problems found")
        for issue in problems:
            print(f"- {issue}")
    else:
        print(f"{config.hostname}: matches the baseline")

    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())