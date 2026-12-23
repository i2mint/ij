# About this build

This documentation was built on **2026-12-23 17:02 UTC** from commit 83b8e0e on branch master, for **ij 0.1.21** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 83b8e0ede3963f500ea3dee9d614491a34c78e92 |
| Branch              | master                                   |
| Tags at this commit | 0.1.21                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/ij             |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/ij                                                                     |
| Run          | 51388421880                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | b1a5a98a50800a52d6ba42a76ed874a94aade9fb (in the history of the built commit) |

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

Latest release: 0.1.21, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/ij && cd ij
git checkout 83b8e0ede3963f500ea3dee9d614491a34c78e92
pip install "epythet==0.2.31"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
