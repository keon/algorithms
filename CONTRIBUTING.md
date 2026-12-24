# Contributing

We love pull requests from everyone. By contributing to this repository, you
agree to abide by the [Code of Conduct](CODE_OF_CONDUCT.md).

## Development setup

Use Python 3.10 or later. [Fork the repository][fork], clone your fork and
create a branch for the change. From the repository root, run the following
commands in a shell.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell.

## Adding or changing an implementation

- Put each module under its topic, such as [array](algorithms/array) or
  [dynamic programming](algorithms/dynamic_programming). Reuse the shared
  types in [data_structures](algorithms/data_structures) where applicable.
  Keep dependencies one-way. Algorithms can use data structures, and data
  structures should work independently of the algorithm modules.
  `algorithms.common` exists only for older imports.
- Document inputs, edge cases and complexity in a [docstring][docstr].
  Include type hints, a short runnable example and tests under [tests](tests).
  The package mypy check rejects explicit `Any`. Use type variables for
  values that pass through an algorithm and protocols for required operations.
  Add a consumer case in [test_public_api.py](tests/test_public_api.py)
  when changing how public types work together.
- Run `python tools/catalog.py` after adding, renaming or removing modules.
  Edit labels and descriptions in the README, then rerun the command to
  update [the website index](docs/catalog.js). The generator includes nested
  implementation modules and skips private helpers, package initializers
  and compatibility re-exports.
- Preview the site with `python -m http.server` from the repository root
  and open [the local catalog](http://localhost:8000/docs/). It reads code
  from your checkout. For a hosted preview, add `?ref=branch-name` or a
  commit SHA to the catalog URL.

## Verification

Run the same checks as the test workflow before opening a pull request.

```bash
ruff check algorithms tests tools
python -m mypy --strict algorithms tests/test_public_api.py
python -m pytest
python -m pytest --doctest-modules algorithms
python tools/catalog.py --check
python tools/check_examples.py
```

Use `# => ` for expected printed output in README Python blocks. The example
checker compares every line of output in a fresh process.

To verify packaging, start with a clean checkout and an empty `dist/` directory.
Run `python -m build` and `python tools/check_distribution.py`. The
[package job](.github/workflows/python-app.yml) also installs the wheel in
a fresh environment, checks every import and type-checks a client script.

## Pull requests

Write a [clear commit message][commit], push to your fork and
[open a pull request][pr]. Describe the change and how you tested it.

## Issues
Submit a [new issue][newissue] if there is an algorithm to add, or if a bug was found in an existing algorithm. Before submitting a new issue please review the [existing issues][issues] to avoid creating duplicates. Also, consider resolving current issues or contributing to the discussion on an issue.

## Collaborators
You can ask for any help or clarifications from the collaborators.  
[Keon Kim](https://github.com/keon)

[Rahul Goswami](https://github.com/goswami-rahul)

[Ankit Agarwal](https://github.com/ankit167)

[Hai Hoang Dang](https://github.com/danghai)

[Saad](https://github.com/SaadBenn)

[fork]: https://help.github.com/articles/fork-a-repo/
[docstr]: https://www.python.org/dev/peps/pep-0257/#multi-line-docstrings
[commit]: http://tbaggery.com/2008/04/19/a-note-about-git-commit-messages.html
[pr]: https://github.com/keon/algorithms/compare/
[newissue]: https://github.com/keon/algorithms/issues/new
[issues]: https://github.com/keon/algorithms/issues/
