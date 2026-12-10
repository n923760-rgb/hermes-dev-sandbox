"""Count lines and whitespace-delimited words in a UTF-8 text file."""

import argparse
import sys
from pathlib import Path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="UTF-8 text file to read")
    args = parser.parse_args(argv)

    try:
        text = args.path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        print(f"text_stats: input is not valid UTF-8: {str(args.path)!r}", file=sys.stderr)
        return 1
    except OSError:
        print(f"text_stats: cannot read input: {str(args.path)!r}", file=sys.stderr)
        return 1

    print(f"Lines: {len(text.splitlines())}")
    print(f"Words: {len(text.split())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
