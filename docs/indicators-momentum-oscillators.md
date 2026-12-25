# Indicator Reference: Momentum Oscillators

Oscillators built from price changes, ranges, or bar-level price movement.

[Full index and shared conventions](indicators.md) · [All detailed reference pages](indicators.md#detailed-reference-pages)

## Momentum

### RSI — Relative Strength Index

The share of recent price movement that was upward, scaled to $[0, 100]$.
Each bar's change is split into a gain and a loss:

$$G_t = \max(P_t - P_{t-1},\, 0), \qquad L_t = \max(P_{t-1} - P_t,\, 0)$$

Both are smoothed with **Wilder's moving average** — an EMA with
$\alpha = 1/n$ — seeded with the mean of the first $n$ changes:

$$\bar{G}_t = \frac{(n-1)\,\bar{G}_{t-1} + G_t}{n}, \qquad
\bar{L}_t = \frac{(n-1)\,\bar{L}_{t-1} + L_t}{n}$$

$$\mathrm{RSI}_t = \begin{cases}
100 \cdot \dfrac{\bar{G}_t}{\bar{G}_t + \bar{L}_t} & \text{if } \bar{G}_t + \bar{L}_t > 0 \\[2mm]
50.0 & \text{otherwise}
\end{cases}$$

That ratio form is algebraically identical to
$100 - \dfrac{100}{1 + \bar{G}_t/\bar{L}_t}$ without dividing by zero when
$\bar{L}_t = 0$.

```python
from polars_talibs import rsi

df.with_columns(rsi("close", 14).alias("rsi_14"))
```

On Wilder's own worked example the first output is **70.4641**, matching the
published value and TA-Lib.

**Warm-up.** $n$ leading nulls — one row lost to the difference, then $n$
changes needed for the seed. This matches the TA-Lib `RSI` lookback.

**Degenerate windows.** When neither a gain nor a loss has been seen, `rsi`
reports the neutral **50.0** (matching TA-Lib).

**Null handling.** Inherited from `ema`: a null delays the seed to the first
complete, null-free window.

**Implementation.** `diff` then `clip` to split gains from losses — `clip`
preserves nulls, whereas a `when/otherwise` chain would turn the leading null
into `0.0` and shorten the warm-up. Each side is smoothed with `ema(..., alpha=1/window)`.

**Source / Reference.** Wilder, *New Concepts in Technical Trading Systems* (1978); TA-Lib `RSI` (`ta_RSI.c`).

### CMO — Chande Momentum Oscillator

The same Wilder-smoothed gains and losses as the RSI, but centred on zero:

$$\mathrm{CMO}_t = \begin{cases}
100 \cdot \dfrac{\bar{G}_t - \bar{L}_t}{\bar{G}_t + \bar{L}_t} & \text{if } \bar{G}_t + \bar{L}_t > 0 \\[2mm]
0.0 & \text{otherwise}
\end{cases}$$

Away from a flat window this is exactly $2\,\mathrm{RSI}_t - 100$. A window with
neither a gain nor a loss reports **0.0** — matching TA-Lib (whereas `rsi`
reports `50.0`).

> **Canonical / TA-Lib note.** Chande's original textbook formulation uses
> rolling **sums** of gains and losses over $n$ bars rather than Wilder's
> smoothing; TA-Lib's `CMO` uses Wilder's smoothing (matching this library).

**Source / Reference.** Chande & Kroll, *The New Technical Trader* (1994); TA-Lib `CMO` (`ta_CMO.c`).

### MFI — Money Flow Index

A volume-weighted RSI. Each bar gets a typical price and a raw money flow:

$$\mathrm{TP}_t = \frac{H_t + L_t + C_t}{3}, \qquad
\mathrm{MF}_t = \mathrm{TP}_t \cdot V_t$$

The flow counts as positive or negative according to the direction the typical
price moved, and a bar with an unchanged typical price contributes nothing:

$$\mathrm{MF}^{+}_t = \begin{cases} \mathrm{MF}_t & \mathrm{TP}_t > \mathrm{TP}_{t-1} \\ 0 & \text{otherwise} \end{cases}
\qquad
\mathrm{MF}^{-}_t = \begin{cases} \mathrm{MF}_t & \mathrm{TP}_t < \mathrm{TP}_{t-1} \\ 0 & \text{otherwise} \end{cases}$$

$$\mathrm{MFI}_t = \begin{cases}
100 \cdot \dfrac{\sum_{i=0}^{n-1} \mathrm{MF}^{+}_{t-i}}
{\sum_{i=0}^{n-1} \mathrm{MF}^{+}_{t-i} + \sum_{i=0}^{n-1} \mathrm{MF}^{-}_{t-i}} & \text{if denominator} > 0 \\[2mm]
0.0 & \text{otherwise}
\end{cases}$$

Unlike RSI, MFI uses plain **rolling sums**, not Wilder smoothing.

```python
from polars_talibs import mfi

df.with_columns(mfi("high", "low", "close", "volume", 14).alias("mfi_14"))
```

**Warm-up.** $n$ leading nulls, matching the TA-Lib `MFI` lookback.

**Degenerate windows.** A window with no money flow reports **0.0**, following
TA-Lib.

**Null handling.** A null in any of the four inputs blanks the $n$ overlapping
windows.

**Difference from TA-Lib.** TA-Lib treats a typical-price move as "no movement"
when it falls inside a relative epsilon dead-zone. `polars_talibs` compares
against exact zero instead.

**Source / Reference.** Quong & Soudack (1989); StockCharts ChartSchool; TA-Lib `MFI` (`ta_MFI.c`).

### STOCH — Stochastic Oscillator (Slow)

Where the close sits inside its recent high/low range, as a percentage. Raw
fast %K is:

$$\mathrm{FastK}_t = \begin{cases}
100 \cdot \dfrac{C_t - \min_{i<f} L_{t-i}}{\max_{i<f} H_{t-i} - \min_{i<f} L_{t-i}} & \text{if } \max_{i<f} H_{t-i} > \min_{i<f} L_{t-i} \\[2mm]
0.0 & \text{otherwise}
\end{cases}$$

with $f$ = `fastk_period`. Raw fast %K is smoothed twice with simple moving
averages:

$$\%K_t = \mathrm{SMA}_k(\mathrm{FastK})_t, \qquad
\%D_t = \mathrm{SMA}_d(\%K)_t$$

```python
import polars as pl
from polars_talibs import stoch

ohlc.with_columns(stoch("high", "low", "close", 5, 3, 3).alias("st")).unnest("st")
```

Returns a **struct** with fields `k` and `d`, both in $[0, 100]$.

**Warm-up.** $(f - 1) + (k - 1) + (d - 1)$ leading nulls, matching TA-Lib. Both
fields start on that same row.

**Source / Reference.** George Lane (1950s); Murphy, *Technical Analysis of the Financial Markets* (1999); TA-Lib `STOCH` (`ta_STOCH.c`).

### STOCHF — Stochastic Fast Oscillator

The unsmoothed fast pair using `fastk_period` ($f$) and `fastd_period` ($d$):

$$\mathrm{FastK}_t = 100 \cdot
\frac{C_t - \min_{i<f} L_{t-i}}{\max_{i<f} H_{t-i} - \min_{i<f} L_{t-i}},
\qquad
\mathrm{FastD}_t = \mathrm{SMA}_d(\mathrm{FastK})_t$$

Flat ranges report `0.0`. Warm-up is $(f - 1) + (d - 1)$ leading nulls.

**Source / Reference.** George Lane (1950s); TA-Lib `STOCHF` (`ta_STOCHF.c`).

### STOCHRSI — Stochastic Relative Strength Index

Applies `stochf` to the `rsi` series $R_t = \mathrm{RSI}_n(P)_t$, using $R_t$ as
high, low, and close alike:

$$\mathrm{FastK}^{\mathrm{RSI}}_t = 100 \cdot
\frac{R_t - \min_{i<f} R_{t-i}}{\max_{i<f} R_{t-i} - \min_{i<f} R_{t-i}},
\qquad
\mathrm{FastD}^{\mathrm{RSI}}_t = \mathrm{SMA}_d(\mathrm{FastK}^{\mathrm{RSI}})_t$$

Flat RSI ranges report `0.0`. Warm-up is $n + (f - 1) + (d - 1)$ leading nulls.

**Source / Reference.** Chande & Kroll, *The New Technical Trader* (1994); TA-Lib `STOCHRSI` (`ta_STOCHRSI.c`).

### WILLR — Williams %R

The mirror of raw fast %K on a $[-100, 0]$ scale:

$$\mathrm{WILLR}_t = \begin{cases}
-100 \cdot \dfrac{\max_{i<n} H_{t-i} - C_t}{\max_{i<n} H_{t-i} - \min_{i<n} L_{t-i}} & \text{if } \max_{i<n} H_{t-i} > \min_{i<n} L_{t-i} \\[2mm]
0.0 & \text{otherwise}
\end{cases}$$

Warm-up is $n - 1$ leading nulls.

**Source / Reference.** Larry Williams, *How I Made One Million Dollars Last Year Trading Commodities* (1979); TA-Lib `WILLR` (`ta_WILLR.c`).

### CCI — Commodity Channel Index

How far the typical price has strayed from its own recent mean, measured in
units of mean absolute deviation:

$$\mathrm{TP}_t = \frac{H_t + L_t + C_t}{3}, \qquad
M_t = \frac{1}{n}\sum_{i=0}^{n-1} \mathrm{TP}_{t-i}$$

$$D_t = \frac{1}{n}\sum_{i=0}^{n-1} \left| \mathrm{TP}_{t-i} - M_t \right|,
\qquad
\mathrm{CCI}_t = \begin{cases}
\dfrac{\mathrm{TP}_t - M_t}{0.015 \cdot D_t} & \text{if } D_t > 0 \\[2mm]
0.0 & \text{otherwise}
\end{cases}$$

The constant $0.015$ is Lambert's, chosen so that roughly 70–80% of readings
land in $[-100, 100]$. Unlike RSI or MFI, CCI is **unbounded**.

```python
from polars_talibs import cci

ohlc.with_columns(cci("high", "low", "close", 14).alias("cci_14"))
```

**Warm-up.** $n - 1$ leading nulls, matching the TA-Lib `CCI` lookback.

**Implementation.** Expands into $n$ shifted terms to compute $D_t$ against the
*current* window's mean $M_t$.

**Source / Reference.** Donald Lambert, "Commodity Channel Index: Tool for Trading Cyclic Trends," *Commodities* (Oct 1980); TA-Lib `CCI` (`ta_CCI.c`).

### BOP — Balance of Power

$$\mathrm{BOP}_t = \begin{cases}
\dfrac{C_t - O_t}{H_t - L_t} & \text{if } H_t > L_t \\[2mm]
0.0 & \text{otherwise}
\end{cases}$$

A single-bar measure with no lookback: `+1` means the bar opened at its low
and closed at its high, `-1` the reverse.

**Source / Reference.** Igor Livshin, "Balance of Market Power," *Technical Analysis of Stocks & Commodities* (Aug 2001); TA-Lib `BOP` (`ta_BOP.c`).

### AO — Awesome Oscillator

$$\mathrm{AO}_t = \mathrm{SMA}_{n_{\text{fast}}}(\mathrm{MEDPRICE})_t - \mathrm{SMA}_{n_{\text{slow}}}(\mathrm{MEDPRICE})_t$$

with defaults $n_{\text{fast}} = 5$ and $n_{\text{slow}} = 34$, where
$\mathrm{MEDPRICE}_t = (H_t + L_t)/2$. Warm-up is $n_{\text{slow}} - 1$.

**Source / Reference.** Bill Williams, *New Trading Dimensions* (1998); Tulip Indicators `ao`. *(Not in TA-Lib.)*

### FISHER — Fisher Transform

Ehlers' transform, which stretches a bounded range reading toward a normal
distribution. The bar's median price $M_t = (H_t + L_t)/2$ is scaled to
$[-1, 1]$ against its $n$-period range, smoothed, clamped to $[-0.999, 0.999]$,
and transformed via $\operatorname{atanh}$:

$$x_t = \begin{cases}
2\left(\dfrac{M_t - \min_{i<n} M_{t-i}}{\max_{i<n} M_{t-i} - \min_{i<n} M_{t-i}} - \dfrac{1}{2}\right) & \text{if } \max_{i<n} M_{t-i} > \min_{i<n} M_{t-i} \\[2mm]
0 & \text{otherwise}
\end{cases}$$

$$u_t = \mathrm{clamp}\!\left(0.33\,x_t + 0.67\,u_{t-1},\ -0.999,\ 0.999\right)$$

$$\mathrm{FISHER}_t = \frac{1}{2}\ln\!\left(\frac{1 + u_t}{1 - u_t}\right) + \frac{1}{2}\mathrm{FISHER}_{t-1},
\qquad \mathrm{signal}_t = \mathrm{FISHER}_{t-1}$$

**Output.** Struct of `fisher` and `signal`.

**Warm-up.** $n - 1$ for `fisher` and $n$ for `signal` (separate warm-ups).

**Implementation.** Runs as a Python scan inside `map_batches`. A null restarts
the recursion.

**Source / Reference.** John Ehlers, "Using the Fisher Transform," *Technical Analysis of Stocks & Commodities* (Nov 2002); Tulip Indicators `fisher`. *(Note: Ehlers' article uses default period 10; this library defaults to 9. Not in TA-Lib.)*
