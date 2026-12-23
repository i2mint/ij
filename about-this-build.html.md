# About this build

This documentation was built on **2026-12-23 17:16 UTC** from commit f1431a4 on branch master, for **ij 0.1.22** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.22) is ahead of the latest release on PyPI (0.1.21): these docs describe unreleased code.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | f1431a4726ceb891fd7aac3452393fb1ff90ae5a |
| Branch              | master                                   |
| Tags at this commit | 0.1.22                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/ij             |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/ij                                                                     |
| Run          | 51391728398                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | f0dfa22a4597b7624218218c3a8cc6d990de3ffc (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.31  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                           |
|---------------|---------------------------|
| theme         | auto (Sphinx theme furo)  |
| accent        | #675900                   |
| api_generator | autosummary               |
| ignore        | tests/, scrap/, examples/ |
| agent_outputs | true                      |
| aggregates    | md                        |
| ai_artifacts  | true                      |

## Package on PyPI

Latest release: 0.1.21, older than the documented version (0.1.22).

## Reproduce

```bash
git clone https://github.com/i2mint/ij && cd ij
git checkout f1431a4726ceb891fd7aac3452393fb1ff90ae5a
pip install "epythet==0.2.31"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
