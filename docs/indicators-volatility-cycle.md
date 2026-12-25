# Indicator Reference: Volatility and Cycle

Volatility and cycle indicators.

[Full index and shared conventions](indicators.md) · [All detailed reference pages](indicators.md#detailed-reference-pages)

## Volatility

### TRANGE — True Range

True Range is the widest of three spans, counting overnight gaps as movement:

$$\mathrm{TR}_t = \max\!\left(H_t - L_t,\ \left|H_t - C_{t-1}\right|,\ \left|L_t - C_{t-1}\right|\right)$$

Warm-up is `1` leading null (no previous close on row 0). A bar is null unless
$H_t$, $L_t$, and $C_{t-1}$ are all known.

**Source / Reference.** Wilder, *New Concepts in Technical Trading Systems* (1978); TA-Lib `TRANGE` (`ta_TRANGE.c`).

### ATR — Average True Range

Wilder's smoothing of True Range — an EMA with $\alpha = 1/n$, seeded with the
simple mean of the first $n$ true ranges:

$$\mathrm{ATR}_t = \frac{(n-1)\,\mathrm{ATR}_{t-1} + \mathrm{TR}_t}{n}, \qquad t \ge n$$

Warm-up is $n$ leading nulls, matching TA-Lib.

```python
import polars as pl
from polars_talibs import atr, true_range

ohlc.with_columns(
    true_range("high", "low", "close").alias("tr"),
    atr("high", "low", "close", 14).alias("atr_14"),
)
```

**Source / Reference.** Wilder, *New Concepts in Technical Trading Systems* (1978); TA-Lib `ATR` (`ta_ATR.c`).

### NATR — Normalized Average True Range

$$\mathrm{NATR}_t = \begin{cases}
100 \cdot \dfrac{\mathrm{ATR}_t}{C_t} & \text{if } C_t \ne 0 \\[2mm]
0.0 & \text{otherwise}
\end{cases}$$

Warm-up is $n$ leading nulls.

**Source / Reference.** TA-Lib `NATR` (`ta_NATR.c`).

### ULCER — Ulcer Index

$$R_t = 100 \cdot \frac{C_t - \max_{0 \le i < n} C_{t-i}}{\max_{0 \le i < n} C_{t-i}},
\qquad \mathrm{UI}_t = \sqrt{\frac{1}{n}\sum_{i=0}^{n-1} R_{t-i}^2}$$

Measures downside drawdown depth and duration only. Warm-up is $2(n-1)$.
Default $n = 14$.

**Source / Reference.** Peter Martin & Byron McCann, *The Investor's Guide to Fidelity Funds* (1989); StockCharts ChartSchool. *(Not in TA-Lib.)*

### CVI — Chaikin's Volatility Index

$$\mathrm{CVI}_t = 100 \cdot \frac{E_t - E_{t-n}}{E_{t-n}},
\qquad E_t = \mathrm{EMA}_n(H - L)_t$$

Default $n = 10$. Warm-up is $2n - 1$. A zero reference average reports `0.0`.

**Source / Reference.** Marc Chaikin; Tulip Indicators `cvi`. *(Not in TA-Lib.)*

### ANNUALIZED_VOLATILITY — Annualized Historical Volatility

$$r_t = \frac{P_t}{P_{t-1}} - 1, \qquad
\mathrm{HV}_t = \sigma_n(r)_t \cdot \sqrt{m}$$

where $\sigma_n$ is the population standard deviation (`ddof=0`) and $m$ =
`periods_per_year` (default `252`). Output is a fraction (`0.25` = 25% per
year). Warm-up is $n$; zero $P_{t-1}$ reports a `0.0` return.

**Source / Reference.** Standard historical volatility; Tulip Indicators `volatility`. *(Renamed to avoid shadowing the `volatility` subpackage. Not in TA-Lib.)*

## Cycle

### HT_* — Hilbert Transform Cycle Indicators (Overview)

John Ehlers' digital signal-processing indicators derive `ht_dcperiod`,
`ht_dcphase`, `ht_phasor`, `ht_sine`, `ht_trendmode`, `ht_trendline`, and
`mama` from a single shared recursion in `polars_talibs/_hilbert.py`:

1. **Four-period weighted price smoother:**
   $$W_t = \frac{4P_t + 3P_{t-1} + 2P_{t-2} + P_{t-3}}{10}$$
2. **Improved Hilbert Transformer channels** (detrender, quadrature $Q_t$,
   rotated in-phase $JI_t$, rotated quadrature $JQ_t$) using Ehlers'
   coefficients $A = 0.0962$, $B = 0.5769$, and bandwidth scale
   $k_t = 0.075\,D_{t-1} + 0.54$:
   $$h_t = k_t\left(A x_t - b_t^{(s)} - \text{prev}^{(p)} + B\,\text{prev\_input}^{(p)}\right)$$
   where $b^{(p)}$ are odd/even parity buffers updated per bar, and $I_t$ is
   the parity-buffered, delayed detrender value.
3. **Homodyne discriminator & smoothing:**
   $$I2_t = 0.2(I_t - JQ_t) + 0.8\,I2_{t-1}, \qquad
   Q2_t = 0.2(Q_t + JI_t) + 0.8\,Q2_{t-1}$$
   $$R_t = 0.2(I2_t I2_{t-1} + Q2_t Q2_{t-1}) + 0.8\,R_{t-1}, \qquad
   X_t = 0.2(I2_t Q2_{t-1} - Q2_t I2_{t-1}) + 0.8\,X_{t-1}$$
4. **Dominant period candidate, clamping, and smoothing:**
   $$D_t^\ast = \begin{cases}
   \dfrac{360^\circ}{\arctan(X_t/R_t) \cdot 180^\circ/\pi}, & R_t \ne 0,\ X_t \ne 0 \\
   D_{t-1}, & \text{otherwise}
   \end{cases}$$
   $$D_t^\ast \leftarrow \operatorname{clamp}\!\left(\operatorname{clamp}(D_t^\ast,\ [0.67 D_{t-1},\ 1.5 D_{t-1}]),\ [6, 50]\right)$$
   $$D_t = 0.2\,D_t^\ast + 0.8\,D_{t-1}, \qquad
   \widehat{D}_t = 0.33\,D_t + 0.67\,\widehat{D}_{t-1}$$

**Null handling.** A null input terminates the scan; every subsequent row is
null.

**Source / Reference.** John Ehlers, *Rocket Science for Traders* (2001); TA-Lib `HT_*` (`ta_HT_*.c`).

### HT_DCPERIOD — Hilbert Transform — Dominant Cycle Period

Reports the smoothed dominant cycle period $\widehat{D}_t$ (in bars), bounded
to $[6, 50]$. Warm-up is `32`.

**Source / Reference.** Ehlers (2001); TA-Lib `HT_DCPERIOD` (`ta_HT_DCPERIOD.c`).

### HT_PHASOR — Hilbert Transform — Phasor Components

Reports the struct `(in_phase, quadrature) = (I_t, Q_t)`. Warm-up is `32`.

**Source / Reference.** Ehlers (2001); TA-Lib `HT_PHASOR` (`ta_HT_PHASOR.c`).

### HT_DCPHASE — Hilbert Transform — Dominant Cycle Phase

With $N_t = \operatorname{round}(\widehat{D}_t)$:

$$a_t = \sum_{k=0}^{N_t-1} \sin\!\left(\frac{2\pi k}{N_t}\right) W_{t-k},
\qquad
b_t = \sum_{k=0}^{N_t-1} \cos\!\left(\frac{2\pi k}{N_t}\right) W_{t-k}$$

$$\phi_t = \begin{cases}
\arctan(a_t/b_t) \cdot \dfrac{180^\circ}{\pi}, & b_t \ne 0 \\[2mm]
\phi_{t-1} - 90^\circ, & b_t = 0,\ a_t < 0 \\
\phi_{t-1} + 90^\circ, & b_t = 0,\ a_t > 0
\end{cases}
+ 90^\circ + \frac{360^\circ}{\widehat{D}_t}
+ \begin{cases} 180^\circ, & b_t < 0 \\ 0^\circ, & b_t \ge 0 \end{cases}$$

Values above $315^\circ$ wrap by subtracting $360^\circ$ (range
$[-45^\circ, 315^\circ]$). Warm-up is `63`.

**Source / Reference.** Ehlers (2001); TA-Lib `HT_DCPHASE` (`ta_HT_DCPHASE.c`).

### HT_SINE — Hilbert Transform — SineWave

Using $\phi_t$ in **degrees** (converted to radians before evaluating
$\sin$):

$$\mathrm{sine}_t = \sin\!\left(\frac{\pi}{180^\circ}\,\phi_t\right),
\qquad
\mathrm{lead\_sine}_t = \sin\!\left(\frac{\pi}{180^\circ}\,(\phi_t + 45^\circ)\right)$$

Returns struct `(sine, lead_sine)`. Warm-up is `63`.

**Source / Reference.** Ehlers (2001); TA-Lib `HT_SINE` (`ta_HT_SINE.c`).

### HT_TRENDLINE — Hilbert Transform — Instantaneous Trendline

With $N_t = \operatorname{round}(\widehat{D}_t)$ and
$A_t = \frac{1}{N_t}\sum_{k=0}^{N_t-1} P_{t-k}$ (raw price, not $W_t$):

$$T_t = \frac{4A_t + 3T_{t-1} + 2T_{t-2} + T_{t-3}}{10}$$

Warm-up is `63`.

**Source / Reference.** Ehlers (2001); TA-Lib `HT_TRENDLINE` (`ta_HT_TRENDLINE.c`).

### HT_TRENDMODE — Hilbert Transform — Trend vs Cycle Mode

Returns `Int8`: `1` while trending, `0` while cycling. Starts in trend mode and
switches to cycle mode on a `sine`/`lead_sine` crossing, during the first half
of the measured period after that crossing, or when the phase rate satisfies:

$$0.67\left(\frac{360^\circ}{\widehat{D}_t}\right) < \phi_t - \phi_{t-1} < 1.5\left(\frac{360^\circ}{\widehat{D}_t}\right)$$

Overrides back to trend mode (`1`) if:

$$\left|\frac{W_t - T_t}{T_t}\right| \ge 0.015$$

Warm-up is `63`.

**Source / Reference.** Ehlers (2001); TA-Lib `HT_TRENDMODE` (`ta_HT_TRENDMODE.c`).

### MSW — MESA Sine Wave

Fixed-period discrete Fourier projection onto one cycle of length $n$ (angles
in **radians**):

$$R_t = \sum_{j=0}^{n-1} \cos\!\left(\frac{2\pi j}{n}\right) P_{t-j}, \qquad
I_t = \sum_{j=0}^{n-1} \sin\!\left(\frac{2\pi j}{n}\right) P_{t-j}$$

$$\varphi_t = \begin{cases}
\left(\arctan\!\left(\dfrac{I_t}{R_t}\right) + \pi\,[R_t < 0] + \dfrac{\pi}{2}\right) \bmod 2\pi & \text{if } |R_t| > 0.001 \\[2mm]
\dfrac{\pi}{2}\,\mathrm{sgn}(I_t) & \text{otherwise}
\end{cases}$$

$$\mathrm{sine}_t = \sin(\varphi_t), \qquad
\mathrm{lead}_t = \sin\!\left(\varphi_t + \frac{\pi}{4}\right)$$

Returns struct `(sine, lead)`. The $|R_t| \le 0.001$ threshold guards against
division near zero. Warm-up is $n - 1$; default $n = 5$.

**Source / Reference.** John Ehlers, *MESA and Trading Market Cycles* (1992); Tulip Indicators `msw`. *(Not in TA-Lib.)*
