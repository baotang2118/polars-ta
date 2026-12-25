# Quick Start

Complete walkthrough for installing and using `polars-talibs` with eager
`DataFrame`s, lazy `LazyFrame`s, struct outputs, and bare `Series` values.

For the full list of indicators and formulas, see [indicators.md](indicators.md).
For the 61 candlestick patterns, see [patterns.md](patterns.md).

## 1. Install

Requires **Python 3.11+** and `polars`.

```sh
pip install polars-talibs
```

From a clone of this repository:

```sh
uv sync        # or: pip install .
```

## 2. A Complete Example (Eager)

Indicators read plain columns, so any DataFrame with the right price columns
works. Saved as [examples/quickstart.py](../examples/quickstart.py) — run it
with `uv run python examples/quickstart.py`:

```python
import polars as pl

from polars_talibs import ema, sma

# 1. Build a frame. In practice use pl.read_csv("prices.csv") or pl.read_parquet(...).
prices = pl.DataFrame(
    {
        "date": pl.date_range(
            pl.date(2024, 1, 1), pl.date(2024, 1, 10), "1d", eager=True
        ),
        "close": [10.0, 11.0, 12.0, 11.5, 13.0, 14.0, 13.5, 15.0, 16.0, 15.5],
    }
)

# 2. Add indicators as new columns. Each call is an expression; .alias names the result.
out = prices.with_columns(
    sma("close", 3).alias("sma_3"),
    ema("close", 3).alias("ema_3"),
)

# 3. Print. `out` is an ordinary pl.DataFrame.
print(out)
```

```text
shape: (10, 4)
┌────────────┬───────┬───────────┬───────────┐
│ date       ┆ close ┆ sma_3     ┆ ema_3     │
│ ---        ┆ ---   ┆ ---       ┆ ---       │
│ date       ┆ f64   ┆ f64       ┆ f64       │
╞════════════╪═══════╪═══════════╪═══════════╡
│ 2024-01-01 ┆ 10.0  ┆ null      ┆ null      │
│ 2024-01-02 ┆ 11.0  ┆ null      ┆ null      │
│ 2024-01-03 ┆ 12.0  ┆ 11.0      ┆ 11.0      │
│ 2024-01-04 ┆ 11.5  ┆ 11.5      ┆ 11.25     │
│ 2024-01-05 ┆ 13.0  ┆ 12.166667 ┆ 12.125    │
│ 2024-01-06 ┆ 14.0  ┆ 12.833333 ┆ 13.0625   │
│ 2024-01-07 ┆ 13.5  ┆ 13.5      ┆ 13.28125  │
│ 2024-01-08 ┆ 15.0  ┆ 14.166667 ┆ 14.140625 │
│ 2024-01-09 ┆ 16.0  ┆ 14.833333 ┆ 15.070312 │
│ 2024-01-10 ┆ 15.5  ┆ 15.5      ┆ 15.285156 │
└────────────┴───────┴───────────┴───────────┘
```

The first rows are `null` while the indicator warms up: a 3-period average needs
3 bars, so rows 1 and 2 are null.

## 3. What Each Call Returns

Calling an indicator does **not** compute anything — it builds a `pl.Expr`. The
frame you pass it to decides when it runs and what you get back:

| Expression | Type | Computed? |
| ---------- | ---- | --------- |
| `sma("close", 3)` | `pl.Expr` | No — just a recipe |
| `df.with_columns(sma("close", 3))` | `pl.DataFrame` | Yes, immediately |
| `lf.with_columns(sma("close", 3))` | `pl.LazyFrame` | No — still a plan |
| `lf.with_columns(...).collect()` | `pl.DataFrame` | Yes, on `collect()` |

## 4. The Same Query, Lazily

Swap `prices` for `prices.lazy()` and add `.collect()`. Saved as
[examples/quickstart_lazy.py](../examples/quickstart_lazy.py) — run it with
`uv run python examples/quickstart_lazy.py`:

```python
import polars as pl

from polars_talibs import ema, sma

prices = pl.LazyFrame(
    {
        "date": pl.date_range(
            pl.date(2024, 1, 1), pl.date(2024, 1, 10), "1d", eager=True
        ),
        "close": [10.0, 11.0, 12.0, 11.5, 13.0, 14.0, 13.5, 15.0, 16.0, 15.5],
    }
)

query = prices.with_columns(
    sma("close", 3).alias("sma_3"),
    ema("close", 3).alias("ema_3"),
)
print("before collect:", type(query).__name__)

out = query.collect()
print("after collect: ", type(out).__name__)
print(out.tail(3))
```

```text
before collect: LazyFrame
after collect:  DataFrame
shape: (3, 4)
┌────────────┬───────┬───────────┬───────────┐
│ date       ┆ close ┆ sma_3     ┆ ema_3     │
│ ---        ┆ ---   ┆ ---       ┆ ---       │
│ date       ┆ f64   ┆ f64       ┆ f64       │
╞════════════╪═══════╪═══════════╪═══════════╡
│ 2024-01-08 ┆ 15.0  ┆ 14.166667 ┆ 14.140625 │
│ 2024-01-09 ┆ 16.0  ┆ 14.833333 ┆ 15.070312 │
│ 2024-01-10 ┆ 15.5  ┆ 15.5      ┆ 15.285156 │
└────────────┴───────┴───────────┴───────────┘
```

## 5. Multiple Price Columns and Struct Outputs

Indicators needing several price columns take them positionally in TA-Lib's
order, and multi-line indicators return a struct. Use `.unnest()` to expand
struct fields into separate columns:

```python
import polars as pl
from polars_talibs import atr, bbands, macd, rsi, sma

n = 40
close = [100 + i * 0.5 + (i % 5) * 1.3 for i in range(n)]
ohlcv = pl.DataFrame(
    {
        "date": pl.date_range(
            pl.date(2024, 1, 1), pl.date(2024, 2, 9), "1d", eager=True
        ),
        "open": [c - 0.4 for c in close],
        "high": [c + 1.0 for c in close],
        "low": [c - 1.0 for c in close],
        "close": close,
        "volume": [1000.0 + 10 * i for i in range(n)],
    }
)

out = ohlcv.with_columns(
    sma("close", 5).alias("sma_5"),
    rsi("close", 14).alias("rsi_14"),
    atr("high", "low", "close", 14).alias("atr_14"),
    bbands("close", 20).alias("bb"),
    macd("close").alias("m"),
).unnest("bb", "m")

oversold = out.filter((pl.col("rsi_14") < 30) | (pl.col("close") < pl.col("lower")))
```

## 6. Inputs Are Expressions Only

Every indicator accepts a column name (`str`) or a `pl.Expr` and nothing else.
Passing a `pl.Series`, `pl.DataFrame`, or `pl.LazyFrame` raises `TypeError` at
call time:

```python
sma(pl.Series("close", [10.0, 11.0, 12.0]), 3)
# TypeError: pl.Series input is not supported; pass a column name or pl.Expr and
# evaluate the result on a frame, e.g. series.to_frame().select(...)
```

For a bare `pl.Series`, wrap it with `to_frame()`. Saved as
[examples/quickstart_series.py](../examples/quickstart_series.py):

```python
close = pl.Series("close", [10.0, 11.0, 12.0, 11.5, 13.0, 14.0])
close.to_frame().select(sma("close", 3)).to_series()

unnamed = pl.Series([10.0, 11.0, 12.0, 11.5, 13.0, 14.0])
unnamed.to_frame("close").select(sma("close", 3)).to_series()
```

Because indicators are expressions, they compose directly:

```python
ohlcv.with_columns(
    sma(rsi("close", 14), 5).alias("smoothed_rsi"),
    (sma("close", 5) - sma("close", 20)).alias("ma_spread"),
    sma(pl.col("high") - pl.col("low"), 10).alias("avg_range"),
)
```

## 7. Missing Values: `null` and `NaN`

Null is the library convention: warm-up rows, windows containing a null input,
and unavailable results are all reported as `null`.

`NaN` is distinct in Polars (`is_null()` is `False` for `NaN`, and `fill_null()`
does not replace it). Indicators do not convert `NaN` to `null`, so `NaN`
propagates into dependent rows. Convert it first if you want it treated as
missing:

```python
df = df.with_columns(pl.col(pl.Float64).fill_nan(None))
```
