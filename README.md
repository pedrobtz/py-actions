# py-actions

Reusable GitHub Actions workflows for Python projects that use [uv](https://docs.astral.sh/uv/).

## Tests

[`tests.yml`](.github/workflows/tests.yml) runs ruff, and pytest on the systems and Pythons that you
name. Each part is off until you ask for it, except ruff.

```yaml
jobs:
  tests:
    uses: pedrobtz/py-actions/.github/workflows/tests.yml@v1
    with:
      linux: '["3.11", "3.12", "3.13"]'
      windows: '["3.11", "3.12", "3.13"]'
      macos: '["3.11 3.13"]'
      lowest: "3.11"
      newest: "3.13"
      pytest-args: -n auto
```

| Input | Meaning | Default |
| --- | --- | --- |
| `linux`, `windows`, `macos` | A JSON list with one job for each item. An item with several Pythons runs them in turn, also after one failed. | `[]`: none |
| `lowest` | The Python for a run with the lowest direct dependencies | none |
| `newest` | The Python for a run with the newest dependencies, whatever `uv.lock` says | none |
| `lint` | Run `ruff check` and `ruff format --check` | `true` |
| `uv-args` | More arguments for `uv run` and `uv sync`, such as `--all-extras` | none |
| `pytest-args` | Arguments for pytest | none |
| `env` | Environment variables for the tests, one `NAME=value` on each line. Not for secrets. | none |
| `check` | A bash script to run after pytest passed, in each job of `linux`, `windows` and `macos`. `uv run` in it uses the Python of that run. | none |
| `cache-path` | A directory to keep from one run to the next, such as one for downloads. Each system has its own, and a changed `uv.lock` starts a new one. | none |
| `working-directory` | Where `pyproject.toml` and `uv.lock` are | `.` |
| `timeout-minutes` | For each test job | `30` |

Arguments are split at spaces, and quotes have no effect. The project needs a `uv.lock`, with pytest and
ruff in its `dev` group.

An account has few macOS runners at a time, for all its repositories. So let a macOS job run
several Pythons, and give each Python on Windows its own job, or the slow systems hold up the rest.

When to run, and what to cancel, is up to the workflow that calls this one.

## Publishing stays with you

There is no shared workflow for the upload to PyPI. [Trusted publishing does not support](https://docs.pypi.org/trusted-publishers/troubleshooting/) an upload
from a reusable workflow, so that job belongs in each project's own `release.yml`.

## Versions

Use `@v1`. It moves to each new `v1.x.y` release, and those don't break callers. An exact tag such as
`@v1.0.0` stays where it is.

Actions of others are pinned to a commit, and Dependabot updates them each week.
[`self-test.yml`](.github/workflows/self-test.yml) runs the workflow on the project in [`sample/`](sample).
