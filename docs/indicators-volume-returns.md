# Indicator Reference: Volume and Returns

Volume-derived indicators and price-return measures.

[Full index and shared conventions](indicators.md) · [All detailed reference pages](indicators.md#detailed-reference-pages)

## Volume

### AD — Chaikin Accumulation/Distribution Line

$$\mathrm{AD}_t = \mathrm{AD}_{t-1} +
\frac{(C_t - L_t) - (H_t - C_t)}{H_t - L_t}\,V_t$$

A bar with $H_t = L_t$ contributes `0.0`. No warm-up.

**Source / Reference.** Marc Chaikin; Murphy, *Technical Analysis of the Financial Markets* (1999); TA-Lib `AD` (`ta_AD.c`).

### ADOSC — Chaikin Accumulation/Distribution Oscillator

$$\mathrm{ADOSC}_t = \mathrm{EMA}_{\text{fast}}(\mathrm{AD})_t - \mathrm{EMA}_{\text{slow}}(\mathrm{AD})_t$$

TA-Lib seeds both averages with the first A/D reading (`mode="recursive"`).
Defaults: `fast=3`, `slow=10`. Warm-up is `slow_period - 1`.

**Source / Reference.** Marc Chaikin; TA-Lib `ADOSC` (`ta_ADOSC.c`).

### OBV — On Balance Volume

$$\mathrm{OBV}_t = \mathrm{OBV}_{t-1} + \mathrm{sgn}(C_t - C_{t-1})\,V_t$$

The first bar seeds the total with its own volume (`OBV_0 = V_0`), matching
TA-Lib. An unchanged close contributes `0.0`. No warm-up.

**Source / Reference.** Joseph Granville, *Granville's New Key to Stock Market Profits* (1963); TA-Lib `OBV` (`ta_OBV.c`).

### CMF — Chaikin Money Flow

$$\mathrm{CMF}_t = \frac{\sum_{i=0}^{n-1}
\dfrac{(C_{t-i} - L_{t-i}) - (H_{t-i} - C_{t-i})}{H_{t-i} - L_{t-i}}\,V_{t-i}}
{\sum_{i=0}^{n-1} V_{t-i}}$$

Bounded in $[-1, 1]$. Zero summed volume reports `0.0`; a zero-range bar
contributes `0.0`. Warm-up is $n - 1$; default $n = 20$.

**Source / Reference.** Marc Chaikin; StockCharts ChartSchool. *(Not in TA-Lib.)*

### FI — Force Index

$$\mathrm{FI}_t = \mathrm{EMA}_n\!\left((C_t - C_{t-1})\,V_t\right)$$

Defaults: $n = 13$. Warm-up is $n$.

**Source / Reference.** Alexander Elder, *Trading for a Living* (1993); StockCharts ChartSchool. *(Not in TA-Lib.)*

### EOM — Ease of Movement

$$\mathrm{EMV}_t = \frac{\left(\dfrac{H_t + L_t}{2} -
\dfrac{H_{t-1} + L_{t-1}}{2}\right)(H_t - L_t)}{V_t} \times 10^8,
\qquad \mathrm{EOM}_t = \mathrm{SMA}_n(\mathrm{EMV})_t$$

The $10^8$ scale factor is the standard box-ratio convention (some platforms
use $10^4$ or $10^6$ depending on share volume magnitude). `window=1` leaves it
unsmoothed; a zero-volume bar reports `0.0`. Default $n = 14$; warm-up is $n$.

**Source / Reference.** Richard W. Arms, Jr., *Volume Cycles in the Stock Market* (1983); StockCharts ChartSchool; Tulip Indicators `emv`. *(Not in TA-Lib.)*

### VPT — Volume-Price Trend

$$\mathrm{VPT}_t = \mathrm{VPT}_{t-1} + \frac{C_t - C_{t-1}}{C_{t-1}}\,V_t$$

Seeds at `0.0` on the first bar. No warm-up.

**Source / Reference.** David Markstein / StockCharts ChartSchool; Tulip Indicators `vpt`. *(Not in TA-Lib.)*

### NVI — Negative Volume Index

$$\mathrm{NVI}_t = \begin{cases}
\mathrm{NVI}_{t-1}\left(1 + \dfrac{C_t - C_{t-1}}{C_{t-1}}\right)
& \text{if } V_t < V_{t-1} \\[2mm]
\mathrm{NVI}_{t-1} & \text{otherwise}
\end{cases}$$

Starts at `start_value` (default `1000.0`). No warm-up. Undefined returns carry
the previous level forward.

**Source / Reference.** Paul Dysart (1930s) & Norman Fosback, *Stock Market Logic* (1976); StockCharts ChartSchool. *(Not in TA-Lib.)*

### PVI — Positive Volume Index

$$\mathrm{PVI}_t = \begin{cases}
\mathrm{PVI}_{t-1}\left(1 + \dfrac{C_t - C_{t-1}}{C_{t-1}}\right)
& \text{if } V_t > V_{t-1} \\[2mm]
\mathrm{PVI}_{t-1} & \text{otherwise}
\end{cases}$$

Starts at `start_value` (default `1000.0`). No warm-up. Undefined returns carry
the previous level forward.

**Source / Reference.** Paul Dysart (1930s) & Norman Fosback, *Stock Market Logic* (1976); StockCharts ChartSchool. *(Not in TA-Lib.)*

### WAD — Williams Accumulation/Distribution

$$\mathrm{WAD}_t = \mathrm{WAD}_{t-1} + \begin{cases}
C_t - \min(L_t, C_{t-1}) & C_t > C_{t-1} \\
C_t - \max(H_t, C_{t-1}) & C_t < C_{t-1} \\
0 & \text{otherwise}
\end{cases}$$

Ignores volume and accumulates close-to-close true-range progress. Seeds at
`0.0`. No warm-up.

**Source / Reference.** Larry Williams, *How I Made One Million Dollars Last Year Trading Commodities* (1979); Tulip Indicators `wad`. *(Not in TA-Lib.)*

### KVO — Klinger Volume Oscillator

$$d_t = H_t - L_t, \qquad
\tau_t = \mathrm{sgn}\!\left((H+L+C)_t - (H+L+C)_{t-1}\right)$$

$$\mathrm{cm}_t = \begin{cases}
d_{t-1} + d_t & \tau_t \ne \tau_{t-1} \\
\mathrm{cm}_{t-1} + d_t & \text{otherwise}
\end{cases}, \qquad
\mathrm{vf}_t = 100\,V_t\,\tau_t\left|2\left(\frac{d_t}{\mathrm{cm}_t} - 1\right)\right|$$

$$\mathrm{KVO}_t = \mathrm{EMA}_{f}(\mathrm{vf})_t - \mathrm{EMA}_{s}(\mathrm{vf})_t$$

Defaults: `fast=34`, `slow=55`. Both EMAs use `mode="recursive"`. Warm-up is
$s$ leading nulls. A trend with $\mathrm{cm}_t = 0$ contributes `0.0`.

> **Canonical / TA-Lib note.** Klinger's published formula is written
> $\mathrm{vf}_t = 100\,V_t\,\tau_t \cdot \left(2\,(d_t/\mathrm{cm}_t) - 1\right)$
> (without absolute value brackets); some implementations wrap the factor in
> $|\cdot|$ (as documented here). See `KNOWLEDGE.md`.

**Source / Reference.** Stephen Klinger, "Identifying Trends with Volume Analysis," *Technical Analysis of Stocks & Commodities* (Dec 1997); Tulip Indicators `kvo`. *(Not in TA-Lib.)*

### MARKETFI — Market Facilitation Index

$$\mathrm{MARKETFI}_t = \frac{H_t - L_t}{V_t}$$

No warm-up; a bar with $V_t = 0$ reports `0.0`.

**Source / Reference.** Bill Williams, *Trading Chaos* (1995); Tulip Indicators `marketfi`. *(Not in TA-Lib.)*

### VWAP — Volume Weighted Average Price (Rolling)

$$\mathrm{VWAP}_t = \frac{\sum_{i=0}^{n-1} \mathrm{TYPPRICE}_{t-i}\,V_{t-i}}
{\sum_{i=0}^{n-1} V_{t-i}}, \qquad \mathrm{TYPPRICE}_t = \frac{H_t + L_t + C_t}{3}$$

Rolling form (not session-anchored). A zero-volume window is **null**. Warm-up
is $n - 1$; default $n = 14$.

**Source / Reference.** Standard institutional VWAP definition (rolling-window variant); Berkowitz, Logue & Noser (1988). *(Not in TA-Lib.)*

## Returns

### DAILY_RETURN — Daily Simple Return

$$\mathrm{DR}_t = 100\left(\frac{P_t}{P_{t-1}} - 1\right)$$

Equivalent to `roc(column, 1)`. Zero $P_{t-1}$ reports `0.0`. Warm-up is `1`.

**Source / Reference.** Standard financial return definition; equivalent to TA-Lib `ROC` with `window=1`.

### DAILY_LOG_RETURN — Daily Logarithmic Return

$$\mathrm{DLR}_t = 100 \ln\!\left(\frac{P_t}{P_{t-1}}\right)$$

Continuously compounded (time-additive) return in percent. Assumes $P_t > 0$.
Warm-up is `1`.

**Source / Reference.** Standard financial log-return definition. *(Not in TA-Lib.)*

### CUMULATIVE_RETURN — Cumulative Return

$$\mathrm{CR}_t = 100\left(\frac{P_t}{P_{0}} - 1\right)$$

where $P_0$ is the first **non-null** value in the series. Zero $P_0$ reports
`0.0`. No warm-up.

**Source / Reference.** Standard holding-period cumulative return definition. *(Not in TA-Lib.)*
