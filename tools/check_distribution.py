"""Check distribution contents against tracked source files in a Git checkout."""

from pathlib import Path
from subprocess import check_output
from tarfile import open as open_tar
from zipfile import ZipFile


def check(label: str, actual: set[str], expected: set[str]) -> None:
    if actual != expected:
        raise SystemExit(
            f"{label}: missing {sorted(expected - actual)}, "
            f"unexpected {sorted(actual - expected)}"
        )
    print(f"{label} contains the expected {len(expected)} files")


def main() -> None:
    tracked = set(check_output(["git", "ls-files"], text=True).splitlines())
    package = {
        name
        for name in tracked
        if name.startswith("algorithms/") and name.endswith(".py")
    }
    package.add("algorithms/py.typed")
    dist = Path("dist")
    (wheel,) = dist.glob("*.whl")
    with ZipFile(wheel) as archive:
        files = {
            name
            for name in archive.namelist()
            if not name.split("/")[0].endswith(".dist-info")
        }
        check(wheel.name, files, package)

    (sdist,) = dist.glob("*.tar.gz")
    with open_tar(sdist) as tar:
        files = {member.name.split("/", 1)[1] for member in tar if member.isfile()}
        # Setuptools adds distribution metadata and a generated setup.cfg.
        files = {
            name
            for name in files
            if not name.startswith("algorithms.egg-info/")
            and name not in {"PKG-INFO", "setup.cfg"}
        }
        tests = {
            name
            for name in tracked
            if name.startswith("tests/") and Path(name).match("test_*.py")
        }
        check(
            sdist.name,
            files,
            package | tests | {"README.md", "LICENSE", "pyproject.toml", "MANIFEST.in"},
        )


if __name__ == "__main__":
    main()
