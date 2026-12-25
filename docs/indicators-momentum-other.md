# Indicator Reference: Other Momentum Indicators

Rate-of-change, price oscillators, and other momentum measures.

[Full index and shared conventions](indicators.md) · [All detailed reference pages](indicators.md#detailed-reference-pages)

## Momentum

### MOM — Momentum

$$\mathrm{MOM}_t = P_t - P_{t-n}$$

Warm-up is $n$ leading nulls.

**Source / Reference.** Classical momentum; TA-Lib `MOM` (`ta_MOM.c`).

### ROC — Rate of Change (Percentage)

$$\mathrm{ROC}_t = \left(\frac{P_t}{P_{t-n}} - 1\right) \cdot 100$$

Reports `0.0` when $P_{t-n} = 0$. Warm-up is $n$.

**Source / Reference.** TA-Lib `ROC` (`ta_ROC.c`); Murphy, *Technical Analysis of the Financial Markets* (1999).

### ROCP — Rate of Change Percentage (Decimal)

$$\mathrm{ROCP}_t = \frac{P_t - P_{t-n}}{P_{t-n}}$$

Reports `0.0` when $P_{t-n} = 0$. Warm-up is $n$.

**Source / Reference.** TA-Lib `ROCP` (`ta_ROCP.c`).

### ROCR — Rate of Change Ratio

$$\mathrm{ROCR}_t = \frac{P_t}{P_{t-n}}$$

Reports `0.0` when $P_{t-n} = 0$. Warm-up is $n$.

**Source / Reference.** TA-Lib `ROCR` (`ta_ROCR.c`).

### ROCR100 — Rate of Change Ratio 100 Scale

$$\mathrm{ROCR100}_t = \frac{P_t}{P_{t-n}} \cdot 100$$

Reports `0.0` when $P_{t-n} = 0$. Warm-up is $n$.

**Source / Reference.** TA-Lib `ROCR100` (`ta_ROCR100.c`).

### APO — Absolute Price Oscillator

$$\mathrm{APO}_t = \mathrm{MA}^{\text{fast}}_t - \mathrm{MA}^{\text{slow}}_t$$

The periods are ordered before use. Defaults: `fast=12`, `slow=26`,
`ma_type="sma"`.

**Source / Reference.** TA-Lib `APO` (`ta_APO.c`).

### PPO — Percentage Price Oscillator

$$\mathrm{PPO}_t = 100 \cdot \frac{\mathrm{MA}^{\text{fast}}_t - \mathrm{MA}^{\text{slow}}_t}{\mathrm{MA}^{\text{slow}}_t}$$

Defaults: `fast=12`, `slow=26`, `ma_type="sma"`. A zero slow average reports
`0.0`.

**Source / Reference.** StockCharts ChartSchool; TA-Lib `PPO` (`ta_PPO.c`).

### PVO — Percentage Volume Oscillator

$$\mathrm{PVO}_t = 100 \cdot \frac{\mathrm{MA}^{\text{fast}}(V)_t - \mathrm{MA}^{\text{slow}}(V)_t}{\mathrm{MA}^{\text{slow}}(V)_t}$$

Defaults: `fast=12`, `slow=26`, `ma_type="ema"` (unlike `ppo`'s TA-Lib `"sma"`
default). A zero slow average reports `0.0`.

**Source / Reference.** StockCharts ChartSchool. *(Not in TA-Lib.)*

### TRIX — 1-Period Rate of Change of Triple Smooth EMA

The one-period percentage rate of change of a triple exponential average:

$$\mathrm{TRIX}_t = 100\left(\frac{e^{(3)}_t}{e^{(3)}_{t-1}} - 1\right),
\qquad e^{(3)} = \mathrm{EMA}_n\!\left(\mathrm{EMA}_n\!\left(\mathrm{EMA}_n(P)\right)\right)$$

**Warm-up.** $3(n-1) + 1$ — the three EMA passes plus the one-bar difference.

**Source / Reference.** Jack Hutson, "Good TRIX," *Technical Analysis of Stocks & Commodities* (Jul 1983); TA-Lib `TRIX` (`ta_TRIX.c`).

### ULTOSC — Ultimate Oscillator

Buying pressure is measured against the lower of today's low and yesterday's
close:

$$\mathrm{BP}_t = C_t - \min(L_t, C_{t-1}), \qquad
\mathrm{TR}_t = \max(H_t, C_{t-1}) - \min(L_t, C_{t-1})$$

$$\mathrm{ULTOSC}_t = \frac{100}{7}\left(
4\frac{\sum_{i=0}^{n_1-1}\mathrm{BP}_{t-i}}{\sum_{i=0}^{n_1-1}\mathrm{TR}_{t-i}} +
2\frac{\sum_{i=0}^{n_2-1}\mathrm{BP}_{t-i}}{\sum_{i=0}^{n_2-1}\mathrm{TR}_{t-i}} +
\frac{\sum_{i=0}^{n_3-1}\mathrm{BP}_{t-i}}{\sum_{i=0}^{n_3-1}\mathrm{TR}_{t-i}}\right)$$

Defaults: $(n_1, n_2, n_3) = (7, 14, 28)$. A term whose range summed to zero
contributes `0.0`. Warm-up is $\max(n_1, n_2, n_3)$.

**Source / Reference.** Larry Williams, *Technical Analysis of Stocks & Commodities* (1985); TA-Lib `ULTOSC` (`ta_ULTOSC.c`).

### MASS — Mass Index

$$\mathrm{MI}_t = \sum_{i=0}^{n_{\text{slow}}-1}
\frac{\mathrm{EMA}_{n_{\text{fast}}}(H - L)_{t-i}}
{\mathrm{EMA}_{n_{\text{fast}}}\!\left(\mathrm{EMA}_{n_{\text{fast}}}(H - L)\right)_{t-i}}$$

Both averages use `mode="recursive"`, making the warm-up
$2(n_{\text{fast}} - 1) + n_{\text{slow}} - 1$. Defaults are `fast=9` and
`slow=25`. Dorsey's "reversal bulge" occurs when MI rises above `27.0` and then
drops below `26.5`.

**Source / Reference.** Donald Dorsey, "The Mass Index," *Technical Analysis of Stocks & Commodities* (Jun 1992); StockCharts ChartSchool; Tulip Indicators `mass`. *(Not in TA-Lib.)*

### DPO — Detrended Price Oscillator

$$\mathrm{DPO}_t = P_{t - k} - \mathrm{SMA}_n(P)_t, \qquad
k = \left\lfloor \frac{n}{2} \right\rfloor + 1$$

> **Alignment note.** This is the **unshifted** mathematical form (matching
> TA-Lib / programmatic pipelines). Charting platforms such as StockCharts and
> TradingView plot the exact same value **shifted left** by $k$ bars so it
> aligns with row $t - k$, leaving $k$ trailing blanks.

Warm-up is $\max(n - 1,\ \lfloor n/2 \rfloor + 1)$. Default $n = 20$.

**Source / Reference.** Joe DiNapoli / StockCharts ChartSchool; Tulip Indicators `dpo`. *(Not in TA-Lib C API docs as a classic oscillator, though widely standardized.)*

### KST — Know Sure Thing

$$\mathrm{KST}_t = 100 \sum_{k=1}^{4} k \cdot
\mathrm{SMA}_{m_k}\!\left(\frac{P_t - P_{t-r_k}}{P_{t-r_k}}\right)_t,
\qquad \mathrm{signal}_t = \mathrm{SMA}_{n_{\text{sig}}}(\mathrm{KST})_t$$

Defaults: $r = (10, 15, 20, 30)$, $m = (10, 10, 10, 15)$, and
$n_{\text{sig}} = 9$. The two fields keep separate warm-ups. A zero reference
price contributes `0.0`.

**Source / Reference.** Martin Pring, *Martin Pring on Market Momentum* (1993); StockCharts ChartSchool. *(Not in TA-Lib.)*

### STC — Schaff Trend Cycle

The MACD line passed through two stochastic stages:

$$M_t = \mathrm{EMA}_{\text{fast}}(P)_t - \mathrm{EMA}_{\text{slow}}(P)_t$$

$$K_t = 100 \cdot \frac{M_t - \min_{i<c} M_{t-i}}{\max_{i<c} M_{t-i} - \min_{i<c} M_{t-i}},
\qquad D_t = \mathrm{EMA}_{k}(K)_t$$

$$\mathrm{STC}_t = \mathrm{EMA}_{d}\!\left(
100 \cdot \frac{D_t - \min_{i<c} D_{t-i}}{\max_{i<c} D_{t-i} - \min_{i<c} D_{t-i}}
\right)_t$$

Defaults: `fast=23`, `slow=50`, cycle `c=10`, `smooth_k=3`, `smooth_d=3` (note
that an EMA of period 3 has $\alpha = 2/(3+1) = 0.5$, matching Schaff's
original smoothing factor of `0.5`). Every average uses `mode="recursive"`; a
flat range reports `0.0`.

**Source / Reference.** Doug Schaff, "Schaff Trend Cycle" (1999); TradingView / standard double-stochastic MACD. *(Not in TA-Lib.)*

### TSI — True Strength Index

$$\mathrm{TSI}_t = 100 \cdot
\frac{\mathrm{EMA}_{f}\!\left(\mathrm{EMA}_{s}(\Delta P)\right)_t}
{\mathrm{EMA}_{f}\!\left(\mathrm{EMA}_{s}(\left|\Delta P\right|)\right)_t},
\qquad \Delta P_t = P_t - P_{t-1}$$

Defaults: slow $s = 25$, fast $f = 13$, giving warm-up $s + f - 1$. A window
with no movement reports `0.0`.

**Source / Reference.** William Blau, *Momentum, Direction, and Divergence* (1995); StockCharts ChartSchool. *(Not in TA-Lib.)*

### FOSC — Forecast Oscillator

$$\mathrm{FOSC}_t = 100 \cdot \frac{P_t - \mathrm{TSF}_{t-1}}{P_t}$$

where $\mathrm{TSF}$ is the linear-regression forecast one bar past its window
(see [statistics](indicators-statistics.md)). Warm-up is $n$; a zero current
value reports `0.0`. `window` must be at least 2.

**Source / Reference.** Tushar Chande, *The New Technical Trader* (1994); Tulip Indicators `fosc`. *(Not in TA-Lib.)*

### QSTICK — Chande Qstick

$$\mathrm{QSTICK}_t = \mathrm{SMA}_n(C - O)_t$$

The average candle body over the window. Warm-up is $n - 1$; default $n = 10$.

**Source / Reference.** Tushar Chande, *The New Technical Trader* (1994); Tulip Indicators `qstick`. *(Not in TA-Lib.)*

### VHF — Vertical Horizontal Filter

$$\mathrm{VHF}_t = \frac{\max_{i<n} P_{t-i} - \min_{i<n} P_{t-i}}
{\sum_{i=0}^{n-1}\left|P_{t-i} - P_{t-i-1}\right|}$$

A straight-line move reads near $(n-1)/n$; a chopping range reads near `0`.
Warm-up is $n$; a window that never moved reports `0.0`. Default $n = 28$.

**Source / Reference.** Adam White, "The Vertical Horizontal Filter," *Futures Magazine* (Aug 1991); Tulip Indicators `vhf`. *(Not in TA-Lib.)*
