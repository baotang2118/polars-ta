# Indicator Reference: Statistics

Statistical measures summarise a window of values rather than reading price
action: they fit a line, measure a spread, or compare two series. They live in
`polars_talibs.statistic` and are re-exported from the package root. See
[indicators.md](indicators.md) for the conventions every function here shares.

## Dispersion

`polars_talibs.statistic.dispersion`.

### VAR — Variance (Population)

Population variance of the window (divided by $n$, not $n - 1$):

$$\mu_t = \frac{1}{n}\sum_{i=0}^{n-1} P_{t-i}, \qquad
\mathrm{VAR}_t = \max\!\left(\frac{1}{n}\sum_{i=0}^{n-1} P_{t-i}^2 - \mu_t^2,\ 0\right)$$

The single-pass identity can land marginally below zero when values are nearly
identical, so the result is clipped at zero. Leading nulls: $n - 1$. Default
$n = 5$.

TA-Lib's `VAR` accepts an `optInNbDev` argument and ignores it; `var` omits
that parameter.

**Source / Reference.** Classical population variance; TA-Lib `VAR` (`ta_VAR.c`).

### STDDEV — Standard Deviation (Population, Scaled)

$$\mathrm{STDDEV}_t = \mathrm{nbdev} \cdot \sqrt{\mathrm{VAR}_t}$$

where `nbdev` (default `1.0`) scales the population standard deviation (e.g.,
`2.0` for two standard deviations). Leading nulls: $n - 1$. Default $n = 5$.

**Source / Reference.** Classical population standard deviation; TA-Lib `STDDEV` (`ta_STDDEV.c`).

### ZSCORE — Standard Score (Z-Score)

How far the current value sits from its own rolling mean, measured in standard
deviations:

$$\mu_t = \frac{1}{n}\sum_{i=0}^{n-1} P_{t-i}, \qquad
\sigma_t = \sqrt{\frac{1}{n - \mathrm{ddof}}\sum_{i=0}^{n-1}\left(P_{t-i} - \mu_t\right)^2}$$

$$\mathrm{ZSCORE}_t = \begin{cases}
\dfrac{P_t - \mu_t}{\sigma_t} & \text{if } \sigma_t > 0 \\[2mm]
\text{null} & \text{otherwise}
\end{cases}$$

`ddof=0` (default) uses population standard deviation; `ddof=1` uses sample
standard deviation. A constant window (including `window=1`) yields `null`.
Leading nulls: $n - 1$. Default $n = 20$.

**Source / Reference.** Standard statistical z-score. *(Not in TA-Lib.)*

## Correlation

`polars_talibs.statistic.correlation`.

### CORREL — Pearson's Correlation Coefficient

Let $S_x, S_y, S_{xx}, S_{yy}, S_{xy}$ denote rolling sums over window $n$ of
$x$, $y$, $x^2$, $y^2$, and $xy$:

$$\mathrm{cov}_t = S_{xy} - \frac{S_x S_y}{n}, \qquad
\mathrm{spread}_t = \left(S_{xx} - \frac{S_x^2}{n}\right)\left(S_{yy} - \frac{S_y^2}{n}\right)$$

$$r_t = \begin{cases}
\dfrac{\mathrm{cov}_t}{\sqrt{\mathrm{spread}_t}} & \text{if } \mathrm{spread}_t > 0 \\[2mm]
0.0 & \text{otherwise}
\end{cases}$$

Bounded in $[-1, 1]$. Leading nulls: $n - 1$. Default $n = 30$.

**Source / Reference.** Karl Pearson (1895); TA-Lib `CORREL` (`ta_CORREL.c`).

### BETA — Beta (Systematic Risk / Return Slope)

Both series are converted to simple returns:

$$x_t = \frac{M_t - M_{t-1}}{M_{t-1}}, \qquad
y_t = \frac{A_t - A_{t-1}}{A_{t-1}}$$

where $M$ is `market` (benchmark) and $A$ is `asset`, with a zero previous
value yielding a `0.0` return. With rolling sums over window $n$:

$$\beta_t = \begin{cases}
\dfrac{n S_{xy} - S_x S_y}{n S_{xx} - S_x^2} & \text{if } n S_{xx} - S_x^2 > 0 \\[2mm]
0.0 & \text{otherwise}
\end{cases}$$

Leading nulls: $n$ (one bar consumed converting prices to returns). Default
$n = 5$.

> **Canonical / TA-Lib note.** TA-Lib's `TA_BETA(inReal0, inReal1)` places
> `inReal0` (benchmark) on the $x$-axis and `inReal1` (stock) on the $y$-axis.
> `polars_talibs.beta(asset, market)` keeps the conventional financial call
> order while placing `market` on the $x$-axis.

**Source / Reference.** Sharpe, CAPM (1964); TA-Lib `BETA` (`ta_BETA.c`).

## Linear Regression

`polars_talibs.statistic.regression`. All five functions fit the same
ordinary least-squares line through the window with oldest bar at $j = 0$ and
newest bar at $j = n - 1$ (`window >= 2`):

$$S_y = \sum_{j=0}^{n-1} P_{t-(n-1)+j}, \qquad
S_{jy} = \sum_{j=0}^{n-1} j\,P_{t-(n-1)+j}$$

$$m_t = \frac{12\left(S_{jy} - S_y\,\dfrac{n - 1}{2}\right)}{n(n - 1)(n + 1)},
\qquad
b_t = \frac{S_y}{n} - m_t\,\frac{n - 1}{2}$$

Leading nulls: $n - 1$ for all five. Default $n = 14$.

### LINEARREG — Linear Regression

$$\mathrm{LINEARREG}_t = b_t + m_t(n - 1)$$

Fitted line evaluated at the current bar ($j = n - 1$).

**Source / Reference.** Ordinary least squares; TA-Lib `LINEARREG` (`ta_LINEARREG.c`).

### LINEARREG_SLOPE — Linear Regression Slope

$$\mathrm{LINEARREG\_SLOPE}_t = m_t$$

Rate of change (gradient) per bar.

**Source / Reference.** Ordinary least squares; TA-Lib `LINEARREG_SLOPE` (`ta_LINEARREG_SLOPE.c`).

### LINEARREG_INTERCEPT — Linear Regression Intercept

$$\mathrm{LINEARREG\_INTERCEPT}_t = b_t$$

Fitted line evaluated at the window's first bar ($j = 0$).

**Source / Reference.** Ordinary least squares; TA-Lib `LINEARREG_INTERCEPT` (`ta_LINEARREG_INTERCEPT.c`).

### LINEARREG_ANGLE — Linear Regression Angle

$$\mathrm{LINEARREG\_ANGLE}_t = \arctan(m_t) \cdot \frac{180^\circ}{\pi}$$

Slope angle in **degrees**. Depends on the vertical scale of the input.

**Source / Reference.** Ordinary least squares; TA-Lib `LINEARREG_ANGLE` (`ta_LINEARREG_ANGLE.c`).

### TSF — Time Series Forecast

$$\mathrm{TSF}_t = b_t + m_t\,n = \mathrm{LINEARREG}_t + m_t$$

Fitted line extrapolated one bar past the end of the window ($j = n$).

**Source / Reference.** Ordinary least squares; TA-Lib `TSF` (`ta_TSF.c`).
