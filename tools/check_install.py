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

    if "algorithms.data_structures" in sys.modules:
        raise SystemExit("Importing algorithms loaded the entire container package")
    structures = algorithms.data_structures
    if structures is not import_module("algorithms.data_structures"):
        raise SystemExit("Top-level data_structures export is inconsistent")

    if not set(structures.__all__) <= set(dir(structures)):
        raise SystemExit("Some lazy data structure exports are missing from dir()")
    if algorithms.ListNode is not structures.ListNode:
        raise SystemExit("Top-level ListNode export is inconsistent")
    loaded = {m for m in sys.modules if m.startswith("algorithms.data_structures.")}
    if loaded != {"algorithms.data_structures.linked_list"}:
        raise SystemExit(f"Unexpected imports for ListNode: {sorted(loaded)}")
    # Loading containers must never import algorithms or compatibility modules.
    for symbol in structures.__all__:
        getattr(structures, symbol)
    dependencies = {
        name
        for name in sys.modules
        if name.startswith("algorithms.")
        and name != "algorithms.data_structures"
        and not name.startswith("algorithms.data_structures.")
    }
    if dependencies:
        raise SystemExit(
            f"Unexpected data structure dependencies: {sorted(dependencies)}"
        )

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
