# pytest-summary

![Workflow badge](https://github.com/dariocurr/pytest-summary/actions/workflows/validate.yml/badge.svg)

Pytest failures in GitHub Actions are buried in raw job logs. `pytest-summary` runs your tests and posts a readable pass/fail table on the workflow run page.

## Features

* One-step setup: installs `pytest` and runs it for you
* Shows failed tests only by default; `show` selects `fail`, `pass`, `skip`, `all` or `none`
* Installs `pytest` plugins through `extensions`
* Passes any `pytest` flags through `options`
* Picks test files or glob patterns through `paths`
* Can write the summary to a Markdown file with `output`, for pull request comments or artifacts

![Example summary](https://user-images.githubusercontent.com/48800335/171606700-86ff892f-11d6-43e9-8f8c-ef9b1e459d3a.png)

New here? Read the [tutorial](https://dariocurr.medium.com/show-a-helpful-pytest-summary-on-github-actions-2351faa92fe).

---

## Getting Started

Add this job to a workflow (for example `.github/workflows/tests.yml`). The action needs Python to be set up first, here with [setup-python](https://github.com/actions/setup-python):

```yaml
name: tests

on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - uses: dariocurr/pytest-summary@v2
```

`@v2` follows the latest v2.x release; pin a tag like `@v2.6` for fully reproducible builds.

---

## Options

Options are specified on the [`with`](https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions#jobsjob_idstepswith) map of the action.

* **`extensions`**: the `pytest` extensions to install along `pytest` (optional, by default no extensions are included). For example:

    ```yaml
    - uses: dariocurr/pytest-summary@v2
      with:
        extensions: pytest-asyncio pytest-cov
    ```

* **`options`**: the `pytest` options (optional, by default no options are included).
  To specify them correctly, please have a look [here](https://docs.pytest.org). For example:

    ```yaml
    - uses: dariocurr/pytest-summary@v2
      with:
        options: -vv -s
    ```

* **`output`**: the path where to create the output (optional, by default the output will be the workflow summary)
  The path to the GitHub-flavored Markdown (GFM) output file to populate with the `pytest` summary markdown data. For example:

    ```yaml
    - uses: dariocurr/pytest-summary@v2
      with:
        output: test-summary.md
    ```

* **`paths`**: the path to the folders or files containing the tests (optional, by default `tests`)
  You can specify glob patterns, including `**` to match the pattern recursively, or specify multiple test paths on multiple lines. The input is substituted into a bash command line, so keep the trailing backslashes on multi-line values. For example:

    ```yaml
    - uses: dariocurr/pytest-summary@v2
      with:
        paths: tests/**.py
    ```

    or

    ```yaml
    - uses: dariocurr/pytest-summary@v2
      with:
        paths: |
          tests/test_file_1.py \
          tests/test_file_2.py
    ```

* **`show`**: which tests have to be shown in the summary (optional, by default `fail`)
  This controls whether a test summary table is created or not, as well as which tests are included. It can be `all`, `none`, `pass`, `skip` or `fail`. The default is `fail`, that is, the summary table will only show the failed tests. For example, if you wanted to show failed and skipped tests:

    ```yaml
    - uses: dariocurr/pytest-summary@v2
      with:
        show: "fail, skip"
    ```

---

## Upload the markdown

The `pytest-summary` step generates a summary in GitHub-flavored Markdown (GFM).
Once the markdown is generated, you can upload it as a build artifact, add it to a pull request comment, or add it to an issue.
For example, to upload the markdown generated in the prior example as a build artifact:

```yaml
- name: Upload test summary
  uses: actions/upload-artifact@v4
  with:
    name: test-summary
    path: test-summary.md
  if: always()
```

> Note the `if: always()` conditional in this workflow step: you should always use this so that the upload step runs even if the previous steps have failed. This allows your test step to fail (due to failing tests) but still produce a test summary.

---

## Credits

Built on top of [test-summary/action](https://github.com/test-summary/action).
