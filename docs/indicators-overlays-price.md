# Indicator Reference: Price Overlays

Bands, channels, stops, rolling midpoints, and price transforms.

[Full index and shared conventions](indicators.md) · [All detailed reference pages](indicators.md#detailed-reference-pages)

## BBANDS — Bollinger Bands

A moving average with a volatility envelope: the band width expands when the
recent standard deviation rises and contracts when the market is quiet.

$$\mathrm{middle}_t = \mathrm{SMA}_t, \qquad
\sigma_t = \sqrt{\frac{1}{n - \mathrm{ddof}} \sum_{i=0}^{n-1}
\left(P_{t-i} - \mathrm{middle}_t\right)^2}$$

$$\mathrm{upper}_t = \mathrm{middle}_t + k\,\sigma_t, \qquad
\mathrm{lower}_t = \mathrm{middle}_t - k\,\sigma_t$$

where $k$ is `num_std`, defaulting to `2.0`.

```python
import polars as pl
from polars_talibs import bbands

df = pl.DataFrame({"close": [1.0, 3.0, 2.0, 6.0, 5.0]})
df.with_columns(bbands("close", 3).alias("bb")).unnest("bb")
```

`bbands` returns a **struct** with fields `lower`, `middle`, and `upper`, so one
call stays one expression. Unnest it as above, or pull a single band out:

```python
df.with_columns(bbands("close", 20).struct.field("upper").alias("bb_upper"))
```

**Degrees of freedom.** `ddof=0` (the default) is the population deviation used
by TA-Lib. Pass `ddof=1` for the sample deviation, which is Polars' own default
for `rolling_std`. `ddof` must satisfy `0 <= ddof < window`.

**Warm-up.** $n-1$ leading nulls, as for the SMA.

**Null handling.** All three fields are null whenever any of the $n$ values in
the window is null.

**Implementation.** `rolling_mean` and `rolling_std`, both with
`min_samples=window`, combined into a `pl.struct`. A constant window gives
$\sigma = 0$, collapsing all three bands onto the same value rather than
producing a null.

**Source / Reference.** John Bollinger, *Bollinger on Bollinger Bands* (2001); TA-Lib `BBANDS` (`ta_BBANDS.c`).

## DONCHIAN — Donchian Channels

The simplest channel there is: the extremes of the last $n$ bars.

$$\mathrm{upper}_t = \max_{0 \le i < n} H_{t-i}, \qquad
\mathrm{lower}_t = \min_{0 \le i < n} L_{t-i}, \qquad
\mathrm{middle}_t = \frac{\mathrm{upper}_t + \mathrm{lower}_t}{2}$$

A close at the upper edge is a new $n$-bar high — the classic breakout entry of
the Turtle trading system.

```python
from polars_talibs import donchian

ohlc.with_columns(donchian("high", "low", 20).alias("dc")).unnest("dc")
```

Returns a **struct** with fields `lower`, `middle`, and `upper`, matching the
`bbands` field naming.

**Warm-up.** $n - 1$ leading nulls. Unlike Bollinger Bands, the two edges come
from different input columns, so each blanks independently: a null in `high`
nulls `upper` and `middle` but leaves `lower` intact.

**Implementation.** `rolling_max` and `rolling_min` with `min_samples=window`.
This is not a TA-Lib function; the TA-Lib equivalents are the separate `MAX`
and `MIN`.

**Source / Reference.** Richard Donchian (1960s); Faith, *Way of the Turtle* (2007). *(Not a single TA-Lib function.)*

## KELTNER — Keltner Channels

An exponential average with an envelope scaled by the Average True Range:

$$\mathrm{middle}_t = \mathrm{EMA}_n(C)_t, \qquad
\mathrm{upper}_t = \mathrm{middle}_t + k \cdot \mathrm{ATR}_m(H, L, C)_t, \qquad
\mathrm{lower}_t = \mathrm{middle}_t - k \cdot \mathrm{ATR}_m(H, L, C)_t$$

with $n$ = `window` (default 20), $m$ = `atr_window` (default 10), and $k$ =
`multiplier` (default 2.0).

```python
from polars_talibs import keltner

ohlc.with_columns(keltner("high", "low", "close", 20).alias("kc")).unnest("kc")
```

Where Bollinger Bands scale their envelope by the standard deviation of the
**close**, Keltner scales it by the true range, which includes gaps and the
full bar.

| | Bollinger Bands | Keltner Channels |
| --- | --- | --- |
| Centre | SMA of close | EMA of close |
| Width from | standard deviation of close | Average True Range |
| Reacts to gaps | no | yes |

**Separate periods.** The centre line and the envelope take independent
periods; the defaults follow the common 20/10 convention.

**Warm-up.** Per field, as for `donchian`. `middle` depends only on the close
and starts after $n - 1$ rows; the two edges also need the ATR and so start
after $\max(n - 1, m)$ rows.

**Null handling.** Inherited from `ema` and `atr`. A null close blanks all
three fields; a null high or low blanks only the two edges.

**Implementation.** `_ema_expr` for the centre and the shared `_atr_expr` for
the width, so Wilder's smoothing stays a single implementation. This is not a
TA-Lib function.

**Source / Reference.** Linda Bradford Raschke's modern EMA/ATR revision of Chester Keltner's 1960 channel; StockCharts ChartSchool. *(Original Keltner used a 10-day SMA of typical price ± 10-day SMA of high–low range.)*

## SUPERTREND — Supertrend

An ATR band that sits below price in an uptrend and above it in a downtrend,
flipping when price closes through it. Start from basic bands around the bar's
median price:

$$\mathrm{basic}^{+}_t = \frac{H_t + L_t}{2} + m \cdot \mathrm{ATR}_n(H, L, C)_t,
\qquad
\mathrm{basic}^{-}_t = \frac{H_t + L_t}{2} - m \cdot \mathrm{ATR}_n(H, L, C)_t$$

with $m$ = `multiplier`. The **final** (ratcheted) bands prevent the active stop
from moving away from price while the trend holds:

$$\mathrm{final}^{+}_t = \begin{cases}
\mathrm{basic}^{+}_t & \text{if } \mathrm{basic}^{+}_t < \mathrm{final}^{+}_{t-1} \text{ or } C_{t-1} > \mathrm{final}^{+}_{t-1} \\
\mathrm{final}^{+}_{t-1} & \text{otherwise}
\end{cases}$$

$$\mathrm{final}^{-}_t = \begin{cases}
\mathrm{basic}^{-}_t & \text{if } \mathrm{basic}^{-}_t > \mathrm{final}^{-}_{t-1} \text{ or } C_{t-1} < \mathrm{final}^{-}_{t-1} \\
\mathrm{final}^{-}_{t-1} & \text{otherwise}
\end{cases}$$

Trend direction $d_t \in \{+1, -1\}$ flips when the close breaks through the
opposite final band:

$$d_t = \begin{cases}
+1 & \text{if } d_{t-1} = -1 \text{ and } C_t > \mathrm{final}^{+}_t \\
-1 & \text{if } d_{t-1} = +1 \text{ and } C_t < \mathrm{final}^{-}_t \\
d_{t-1} & \text{otherwise}
\end{cases},
\qquad
\mathrm{ST}_t = \begin{cases}
\mathrm{final}^{-}_t & d_t = +1 \\
\mathrm{final}^{+}_t & d_t = -1
\end{cases}$$

```python
from polars_talibs import supertrend

ohlc.with_columns(supertrend("high", "low", "close", 10, 3.0).alias("st")).unnest("st")
```

Returns a **struct** with `supertrend` (`Float64`, the active band in price
units) and `direction` (`Int8`, `1` while rising and `-1` while falling).

**Warm-up.** $n$ leading nulls, inherited from the ATR. The first valid bar is
seeded as an uptrend by convention.

**Implementation — note the cost.** The ratchet is a genuine sequential
recursion implemented with a Python scan inside `map_batches`. Avoid calling it
in a tight loop over many groups.

**Source / Reference.** Olivier Seban (commonly cited creator of SuperTrend); TradingView / standard ATR-ratchet convention. *(Not in TA-Lib.)*

## ICHIMOKU — Ichimoku Kinko Hyo (Ichimoku Cloud)

Five lines built from midpoints of rolling high/low ranges rather than from
averages of closes:

| Field | Japanese Name | Formula |
| ----- | ------------- | ------- |
| `conversion` | Tenkan-sen | $\mathrm{conv}_t = \frac{1}{2}\left(\max_{i<n_c} H_{t-i} + \min_{i<n_c} L_{t-i}\right)$ |
| `base` | Kijun-sen | $\mathrm{base}_t = \frac{1}{2}\left(\max_{i<n_b} H_{t-i} + \min_{i<n_b} L_{t-i}\right)$ |
| `span_a` | Senkou Span A | $\mathrm{span\_a}_t = \frac{1}{2}\left(\mathrm{conv}_{t-d} + \mathrm{base}_{t-d}\right)$ |
| `span_b` | Senkou Span B | $\mathrm{span\_b}_t = \frac{1}{2}\left(\max_{i<n_s} H_{t-d-i} + \min_{i<n_s} L_{t-d-i}\right)$ |
| `lagging` | Chikou Span | $\mathrm{lagging}_t = C_{t+d}$ |

with default periods $n_c = 9$, $n_b = 26$, $n_s = 52$, and displacement
$d = 26$. The region between `span_a` and `span_b` is the *cloud* (kumo); price
above the cloud is bullish, below is bearish.

```python
from polars_talibs import ichimoku

ohlc.with_columns(ichimoku("high", "low", "close").alias("ich")).unnest("ich")
```

> **Lookahead warning.** `lagging` is the close shifted *backward*, so row $t$
> holds $C_{t+d}$ — data from the future relative to row $t$. Do not feed it
> into a backtest signal without re-shifting.

**Warm-up.** Per field: $n_c - 1$ for `conversion`, $n_b - 1$ for `base`,
$n_b - 1 + d$ for `span_a`, $n_s - 1 + d$ for `span_b`; `lagging` has $d$
**trailing** nulls.

**Truncation.** On a chart the leading spans project $d$ bars past the last
candle. Because a DataFrame column cannot exceed its frame length, extend the
frame with empty rows first if you need that projection.

**Source / Reference.** Goichi Hosoda (*Ichimoku Sanjin*), *Ichimoku Kinko Hyo* (1969); StockCharts ChartSchool. *(Not in TA-Lib.)*

## MIDPOINT — Midpoint over Period

$$\mathrm{MIDPOINT}_t = \frac{\max_{0 \le i < n} P_{t-i} + \min_{0 \le i < n} P_{t-i}}{2}, \qquad t \ge n-1$$

Ignores everything between the two extremes, moving only when a new extreme
enters or an old one leaves the window.

**Source / Reference.** TA-Lib `MIDPOINT` (`ta_MIDPOINT.c`).

## MIDPRICE — Midpoint Price over Period

$$\mathrm{MIDPRICE}_t = \frac{\max_{0 \le i < n} H_{t-i} + \min_{0 \le i < n} L_{t-i}}{2}, \qquad t \ge n-1$$

High/low counterpart of `midpoint`.

**Source / Reference.** TA-Lib `MIDPRICE` (`ta_MIDPRICE.c`).

## SAR — Parabolic Stop and Reverse

A trailing stop that accelerates toward price:

$$\mathrm{SAR}_{t+1} = \mathrm{SAR}_t + \mathrm{AF}_t\left(\mathrm{EP}_t - \mathrm{SAR}_t\right)$$

where:
- $\mathrm{EP}_t$ (*extreme point*) is the highest $H$ seen so far while long
  (or the lowest $L$ while short).
- $\mathrm{AF}_t$ (*acceleration factor*) starts at `acceleration` (default
  `0.02`), increments by `acceleration` on each new extreme point, and is
  capped at `maximum` (default `0.2`).
- **Clamping.** While long, $\mathrm{SAR}_{t+1} \le \min(L_t, L_{t-1})$; while
  short, $\mathrm{SAR}_{t+1} \ge \max(H_t, H_{t-1})$.
- **Reversal.** If $L_{t+1} \le \mathrm{SAR}_{t+1}$ while long (or
  $H_{t+1} \ge \mathrm{SAR}_{t+1}$ while short), the position flips, the new
  stop is set to the prior $\mathrm{EP}$, and $\mathrm{AF}$ resets to
  `acceleration`.

The opening direction comes from the sign of the first $-\mathrm{DM}$.

**Warm-up.** One leading null; a null high or low ends the scan, leaving every
later row null.

**Implementation.** Sequential recursion running a Python scan inside
`map_batches`.

**Source / Reference.** Wilder, *New Concepts in Technical Trading Systems* (1978); TA-Lib `SAR` (`ta_SAR.c`).

## SAREXT — Parabolic SAR — Extended

Extends `sar` with separate acceleration parameters for long and short sides,
an explicit `start_value` (positive forces a long start, negative a short one),
and an `offset_on_reverse` fraction applied to the reversal stop:

$$\mathrm{SAREXT}_t = \begin{cases}
+\mathrm{SAR}^{\mathrm{long}}_t & \text{while long} \\
-\mathrm{SAR}^{\mathrm{short}}_t & \text{while short}
\end{cases}$$

Short-side values are **negated** so the sign encodes the current trade side.

**Warm-up.** One leading null; a null high or low ends the scan.

**Source / Reference.** TA-Lib `SAREXT` (`ta_SAREXT.c`).

## AVGPRICE — Average Price

$$\mathrm{AVGPRICE}_t = \frac{O_t + H_t + L_t + C_t}{4}$$

No warm-up; any null input nulls the row.

**Source / Reference.** TA-Lib `AVGPRICE` (`ta_AVGPRICE.c`).

## MEDPRICE — Median Price

$$\mathrm{MEDPRICE}_t = \frac{H_t + L_t}{2}$$

Used by `ao` and `midprice`. No warm-up; any null input nulls the row.

**Source / Reference.** TA-Lib `MEDPRICE` (`ta_MEDPRICE.c`).

## TYPPRICE — Typical Price

$$\mathrm{TYPPRICE}_t = \frac{H_t + L_t + C_t}{3}$$

Used by `cci`, `mfi`, and `vwap`. No warm-up; any null input nulls the row.

**Source / Reference.** TA-Lib `TYPPRICE` (`ta_TYPPRICE.c`).

## WCLPRICE — Weighted Close Price

$$\mathrm{WCLPRICE}_t = \frac{H_t + L_t + 2C_t}{4}$$

No warm-up; any null input nulls the row.

**Source / Reference.** TA-Lib `WCLPRICE` (`ta_WCLPRICE.c`).
