#!/usr/bin/env python3
"""
Entry program for "One Line: The Fridge at Midnight" bounty.
Reads entry.txt from the current directory and writes it to /output/entry.txt.
Falls back to ./output/entry.txt if /output is not writable.
"""

import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).parent
    entry_path = script_dir / "entry.txt"

    if not entry_path.exists():
        print(f"Error: {entry_path} not found", file=sys.stderr)
        return 1

    try:
        content = entry_path.read_text(encoding="utf-8").strip()
    except Exception as e:
        print(f"Error reading {entry_path}: {e}", file=sys.stderr)
        return 1

    # Validate content: 1-280 chars, not only whitespace, one sentence
    if not content:
        print("Error: entry.txt is empty", file=sys.stderr)
        return 1
    if len(content) > 280:
        print(f"Error: entry.txt exceeds 280 characters ({len(content)})", file=sys.stderr)
        return 1
    if content.isspace():
        print("Error: entry.txt contains only whitespace", file=sys.stderr)
        return 1
    if content.count(".") != 1 or not content.endswith("."):
        print("Error: entry.txt must be exactly one sentence ending with a period", file=sys.stderr)
        return 1

    primary_output = Path("/output/entry.txt")
    fallback_output = script_dir / "output" / "entry.txt"

    for output_path in (primary_output, fallback_output):
        try:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(content, encoding="utf-8")
            # Verify write
            written = output_path.read_text(encoding="utf-8")
            if written != content:
                print(f"Error: write verification failed for {output_path}", file=sys.stderr)
                continue
            print(f"Successfully wrote entry to {output_path} ({len(content)} chars)")
            return 0
        except PermissionError:
            continue
        except Exception as e:
            print(f"Error writing to {output_path}: {e}", file=sys.stderr)
            continue

    print("Error: Could not write to /output/entry.txt or ./output/entry.txt", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())