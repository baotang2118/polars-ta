# Indicator Reference: Trend and Direction

Trend-following and directional momentum indicators.

[Full index and shared conventions](indicators.md) · [All detailed reference pages](indicators.md#detailed-reference-pages)

## Momentum

### MACD — Moving Average Convergence/Divergence

The gap between a fast and a slow EMA, compared against a smoothed copy of
itself:

$$\mathrm{MACD}_t = \mathrm{EMA}(P, n_{\text{fast}})_t - \mathrm{EMA}(P, n_{\text{slow}})_t$$

$$\mathrm{signal}_t = \mathrm{EMA}(\mathrm{MACD}, n_{\text{signal}})_t, \qquad
\mathrm{histogram}_t = \mathrm{MACD}_t - \mathrm{signal}_t$$

The MACD line crossing its signal line is the classic trade trigger; the
histogram makes the size and direction of that gap visible.

```python
from polars_talibs import macd

df.with_columns(macd("close", 12, 26, 9).alias("m")).unnest("m")
```

Returns a **struct** with fields `macd`, `signal`, and `histogram`.

**Warm-up.** $(n_{\text{slow}} - 1) + (n_{\text{signal}} - 1)$ leading nulls —
33 rows for the default $(12, 26, 9)$ — matching the TA-Lib `MACD` lookback.
All three fields start together.

**Modes.** `mode` is passed through to every EMA pass; see
[EMA](indicators-overlays-averages.md#ema--exponential-moving-average).

**Source / Reference.** Gerald Appel (late 1970s); Murphy, *Technical Analysis of the Financial Markets* (1999); TA-Lib `MACD` (`ta_MACD.c`).

### MACDEXT — MACD with Controllable MA Type

MACD with a separately selectable moving average type for each pass:

$$\mathrm{MACD}_t = \mathrm{MA}^{(\tau_f)}(P, n_{\text{fast}})_t - \mathrm{MA}^{(\tau_s)}(P, n_{\text{slow}})_t$$

$$\mathrm{signal}_t = \mathrm{MA}^{(\tau_{\text{sig}})}(\mathrm{MACD}, n_{\text{signal}})_t, \qquad
\mathrm{histogram}_t = \mathrm{MACD}_t - \mathrm{signal}_t$$

All three `*_ma_type` parameters default to `"sma"`, matching TA-Lib. All three
fields start on the same row.

**Source / Reference.** TA-Lib `MACDEXT` (`ta_MACDEXT.c`).

### MACDFIX — MACD Fixed 12/26

$$\mathrm{MACD}_t = \mathrm{EMA}(P, 12)_t - \mathrm{EMA}(P, 26)_t, \qquad
\mathrm{signal}_t = \mathrm{EMA}(\mathrm{MACD}, n_{\text{signal}})_t, \qquad
\mathrm{histogram}_t = \mathrm{MACD}_t - \mathrm{signal}_t$$

Same `macd`/`signal`/`histogram` struct as `macd`, with fast/slow fixed at
12/26.

**Source / Reference.** Gerald Appel; TA-Lib `MACDFIX` (`ta_MACDFIX.c`).

### ADX — Average Directional Movement Index

Measures *trend strength* without regard to direction. Each bar's move is
assigned to at most one side, whichever is larger:

$$+\mathrm{DM}_t = \begin{cases} H_t - H_{t-1} & \text{if } H_t - H_{t-1} > L_{t-1} - L_t \text{ and } H_t - H_{t-1} > 0 \\ 0 & \text{otherwise}\end{cases}$$

$$-\mathrm{DM}_t = \begin{cases} L_{t-1} - L_t & \text{if } L_{t-1} - L_t > H_t - H_{t-1} \text{ and } L_{t-1} - L_t > 0 \\ 0 & \text{otherwise}\end{cases}$$

Using Wilder's smoothing (where the constant factor of $n$ cancels between the
numerator and denominator ratios):

$$+\mathrm{DI}_t = 100 \cdot \frac{\overline{+\mathrm{DM}}_t}{\overline{\mathrm{TR}}_t},
\qquad -\mathrm{DI}_t = 100 \cdot \frac{\overline{-\mathrm{DM}}_t}{\overline{\mathrm{TR}}_t}$$

$$\mathrm{DX}_t = 100 \cdot \frac{\left|+\mathrm{DI}_t - (-\mathrm{DI}_t)\right|}{+\mathrm{DI}_t + (-\mathrm{DI}_t)},
\qquad \mathrm{ADX}_t = \mathrm{Wilder}(\mathrm{DX},\ n)_t$$

Conventionally, ADX above 25 indicates a trending market and below 20 a range.

```python
from polars_talibs import adx

ohlc.with_columns(adx("high", "low", "close", 14).alias("a")).unnest("a")
```

Returns a **struct** with fields `adx`, `plus_di`, and `minus_di`.

**Warm-up.** `plus_di` and `minus_di` start after $n$ rows; `adx` starts at
$2n - 1$ (fields are **not** aligned to the latest warm-up).

**Degenerate windows.** Zero smoothed true range gives indicators of `0.0`;
zero $+\mathrm{DI} + (-\mathrm{DI})$ gives a DX of `0.0`.

**Source / Reference.** Wilder, *New Concepts in Technical Trading Systems* (1978); TA-Lib `ADX` (`ta_ADX.c`).

### PLUS_DM — Plus Directional Movement (+DM)

Accumulates raw $+\mathrm{DM}_t$ with **Wilder's running sum**, seeded with
$n - 1$ terms:

$$S_{n-1} = \sum_{i=1}^{n-1} x_i, \qquad
S_t = S_{t-1} - \frac{S_{t-1}}{n} + x_t \quad (t \ge n)$$

Lookback is $n - 1$. `window == 1` short-circuits to the raw movement,
matching TA-Lib.

**Source / Reference.** Wilder (1978); TA-Lib `PLUS_DM` (`ta_PLUS_DM.c`).

### MINUS_DM — Minus Directional Movement (-DM)

Applies the same Wilder running sum $S_t$ to raw $-\mathrm{DM}_t$. Lookback is
$n - 1$.

**Source / Reference.** Wilder (1978); TA-Lib `MINUS_DM` (`ta_MINUS_DM.c`).

### PLUS_DI — Plus Directional Indicator (+DI)

$$+\mathrm{DI}_t = 100 \cdot \frac{S^{+\mathrm{DM}}_t}{S^{\mathrm{TR}}_t}$$

where $S$ is Wilder's running sum. Lookback is $n$ (one additional smoothing
step beyond `plus_dm`). Zero range sum reports `0.0`.

**Source / Reference.** Wilder (1978); TA-Lib `PLUS_DI` (`ta_PLUS_DI.c`).

### MINUS_DI — Minus Directional Indicator (-DI)

$$-\mathrm{DI}_t = 100 \cdot \frac{S^{-\mathrm{DM}}_t}{S^{\mathrm{TR}}_t}$$

Lookback is $n$. Zero range sum reports `0.0`.

**Source / Reference.** Wilder (1978); TA-Lib `MINUS_DI` (`ta_MINUS_DI.c`).

### DX — Directional Movement Index

$$\mathrm{DX}_t = 100 \cdot \frac{\left|+\mathrm{DI}_t - (-\mathrm{DI}_t)\right|}{+\mathrm{DI}_t + (-\mathrm{DI}_t)}$$

Lookback is $n$. Zero denominator reports `0.0`.

**Source / Reference.** Wilder (1978); TA-Lib `DX` (`ta_DX.c`).

### ADXR — Average Directional Movement Index Rating

$$\mathrm{ADXR}_t = \frac{\mathrm{ADX}_t + \mathrm{ADX}_{t-(n-1)}}{2}$$

Lookback is $3n - 2$.

**Degenerate windows.** A zero range sum makes the indicators report `0.0`.
TA-Lib instead holds the previous ADX unchanged in that case; this is a
deliberate divergence noted in `KNOWLEDGE.md`.

**Source / Reference.** Wilder (1978); TA-Lib `ADXR` (`ta_ADXR.c`).

### AROON — Aroon Indicator

$$\mathrm{up}_t = \frac{100}{n}\left(n - \arg\min_{0 \le k \le n}\bigl\{k : H_{t-k} = \max_{0 \le j \le n} H_{t-j}\bigr\}\right)$$

$$\mathrm{down}_t = \frac{100}{n}\left(n - \arg\min_{0 \le k \le n}\bigl\{k : L_{t-k} = \min_{0 \le j \le n} L_{t-j}\bigr\}\right)$$

The window spans $n + 1$ bars (the last $n$ bars **plus** today). `up` reaches
`100` on a new high and decays by $100/n$ per bar since. Repeated extremes
count from the **most recent** occurrence, matching TA-Lib's `<=`/`>=` tie
handling. Lookback is $n$.

**Source / Reference.** Tushar Chande, *The New Technical Trader* (1994) / "A Time Price Oscillator," *Stocks & Commodities* (Sep 1995); TA-Lib `AROON` (`ta_AROON.c`).

### AROONOSC — Aroon Oscillator

$$\mathrm{AROONOSC}_t = \mathrm{up}_t - \mathrm{down}_t \in [-100, 100]$$

Lookback is $n$.

**Source / Reference.** Tushar Chande (1995); TA-Lib `AROONOSC` (`ta_AROONOSC.c`).

### VORTEX — Vortex Indicator

$$\mathrm{VI}^{+}_t = \frac{\sum_{i=0}^{n-1}\left|H_{t-i} - L_{t-i-1}\right|}
{\sum_{i=0}^{n-1}\mathrm{TR}_{t-i}}, \qquad
\mathrm{VI}^{-}_t = \frac{\sum_{i=0}^{n-1}\left|L_{t-i} - H_{t-i-1}\right|}
{\sum_{i=0}^{n-1}\mathrm{TR}_{t-i}}$$

Returns a struct of `plus` ($\mathrm{VI}^+$) and `minus` ($\mathrm{VI}^-$). Both
fields share warm-up $n$; a window with zero summed true range reports `0.0`.

**Source / Reference.** Botes & Siepman, "The Vortex Indicator," *Technical Analysis of Stocks & Commodities* (Jan 2010); StockCharts ChartSchool. *(Not in TA-Lib.)*
