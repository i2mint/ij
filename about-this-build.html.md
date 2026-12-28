# About this build

This documentation was built on **2026-12-28 10:21 UTC** from commit b040474 on branch master, for **ij 0.1.23** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | b040474d9224770601b9320a33d278278725ab43 |
| Branch              | master                                   |
| Tags at this commit | 0.1.23                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/ij             |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/ij                                                                     |
| Run          | 52274578432                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 607e714ab44f1ebb7081de0bb8f7e89b4267c126 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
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

Latest release: 0.1.23, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/ij && cd ij
git checkout b040474d9224770601b9320a33d278278725ab43
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
