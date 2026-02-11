from __future__ import annotations

import argparse
import json

from .core import classify


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", required=True)
    ns = parser.parse_args(argv)
    print(json.dumps(classify(ns.text), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
