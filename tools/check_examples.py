"""Run each README example independently against the installed package."""

import re
import subprocess
import sys
from pathlib import Path


def main() -> None:
    readme = Path(__file__).resolve().parents[1] / "README.md"
    blocks = re.findall(
        r"^```python\n(.*?)^```$", readme.read_text(encoding="utf-8"), re.M | re.S
    )
    if not blocks:
        raise SystemExit("No Python examples found")
    for number, code in enumerate(blocks, start=1):
        expected = re.findall(r"# => (.*)$", code, re.M)
        result = subprocess.run(
            [sys.executable, "-I", "-c", code],
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            timeout=30,
        )
        if result.stdout.splitlines() != expected:
            raise SystemExit(
                f"README example {number} expected {expected!r}, got {result.stdout!r}"
            )
    print(f"Verified {len(blocks)} README examples")


if __name__ == "__main__":
    main()
