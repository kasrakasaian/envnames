"""Compare dotenv key names without printing values. Supports simple single-line assignments and optional export prefixes. Exit code 1 indicates missing keys."""

import argparse
import re
from pathlib import Path


def keys(text):
    result = set()
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.match(r"\s*(?:export\s+)?([A-Za-z_]\w*)\s*=", line, re.ASCII)
        if not match:
            raise ValueError(f"Invalid assignment on line {number}")
        result.add(match[1])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("template", type=Path)
    parser.add_argument("actual", type=Path)
    args = parser.parse_args()
    missing = keys(args.template.read_text("utf-8-sig")) - keys(args.actual.read_text("utf-8-sig"))
    for name in sorted(missing):
        print("Missing", name)
    return int(bool(missing))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        raise SystemExit(str(exc)) from None
