# polars-talibs

A Python technical-indicator library designed around Polars.

<!-- CI Status -->
[![CI](https://github.com/baotang2118/polars-ta/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/baotang2118/polars-ta/actions/workflows/ci.yml)
<!-- PyPI Version -->
[![PyPI Version](https://img.shields.io/pypi/v/polars-talibs.svg?logo=pypi&logoColor=white)](https://pypi.org/project/polars-talibs/)
<!-- Python Versions -->
[![Python Versions](https://img.shields.io/pypi/pyversions/polars-talibs.svg?logo=python&logoColor=white)](https://pypi.org/project/polars-talibs/)
<!-- License -->
[![License](https://img.shields.io/github/license/baotang2118/polars-ta.svg)](LICENSE)
<!-- Code Quality & Tooling -->
[![Coverage Status](https://img.shields.io/codecov/c/github/baotang2118/polars-ta/main.svg?logo=codecov)](https://codecov.io/gh/baotang2118/polars-ta)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

## Install

Requires **Python 3.11+** and `polars`. Current release: `2.0.1`.

```sh
pip install polars-talibs
```

From a clone of this repository:

```sh
uv sync        # or: pip install .
```

## Quick Start

Every indicator takes a column name or `pl.Expr` and returns a `pl.Expr`, so
calls work identically on `DataFrame` and `LazyFrame` and compose directly:

```python
import polars as pl
from polars_talibs import bbands, ema, sma

out = df.with_columns(
    sma("close", 3).alias("sma_3"),
    ema("close", 3).alias("ema_3"),
    bbands("close", 20).alias("bb"),
).unnest("bb")
```

See [docs/quickstart.md](docs/quickstart.md) for the full walkthrough (with
sample outputs, lazy queries, struct outputs, bare `Series` handling, and
`null` vs `NaN` behavior). Runnable scripts live in
[examples/quickstart.py](examples/quickstart.py),
[examples/quickstart_lazy.py](examples/quickstart_lazy.py), and
[examples/quickstart_series.py](examples/quickstart_series.py).

## Documentation

110 technical indicators and 61 candlestick pattern recognisers are documented
with short names, full names, LaTeX math formulas, and source references:

- [docs/quickstart.md](docs/quickstart.md): full getting-started guide and missing-value handling.
- [docs/indicators.md](docs/indicators.md): master index, shared conventions, and warm-up table.
  - [moving averages](docs/indicators-overlays-averages.md) · [price overlays](docs/indicators-overlays-price.md) · [momentum oscillators](docs/indicators-momentum-oscillators.md) · [trend and direction](docs/indicators-momentum-trend.md) · [other momentum](docs/indicators-momentum-other.md) · [volume and returns](docs/indicators-volume-returns.md) · [volatility and cycle](docs/indicators-volatility-cycle.md) · [statistics](docs/indicators-statistics.md)
- [docs/patterns.md](docs/patterns.md): candlestick pattern overview, settings, and warm-ups.
- [docs/patterns-reference.md](docs/patterns-reference.md): formal geometric/mathematical definitions for all 61 patterns.
- [AGENTS.md](AGENTS.md): repository development and validation guidelines.

## Development

```sh
uv sync --dev
uv run pytest                            # full test suite
uv run pytest tests/uat/test_gold_prices.py  # XAU acceptance tests
```

## License

Licensed under the GNU General Public License v3.0 only. See [LICENSE](LICENSE).
