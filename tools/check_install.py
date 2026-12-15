"""Exercise the installed distribution in a fresh, isolated Python process."""

import sys
from importlib import import_module
from pathlib import Path
from pkgutil import walk_packages

import algorithms


def main() -> None:
    location = Path(algorithms.__file__).resolve()
    if not location.is_relative_to(Path(sys.prefix).resolve()):
        raise SystemExit(f"Expected an installed package, imported {location}")

    names = ["algorithms"]
    names.extend(
        info.name for info in walk_packages(algorithms.__path__, "algorithms.")
    )
    for name in names:
        module = import_module(name)
        for symbol in getattr(module, "__all__", ()):
            getattr(module, symbol)
    print(f"Imported {len(names)} modules and their declared exports from {location}")


if __name__ == "__main__":
    main()
