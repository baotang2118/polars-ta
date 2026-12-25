# Indicator Reference: Conventions and Overlays

Formulas and conventions for every indicator implemented in `polars_talibs`.
Indicators are grouped by how they are charted: *overlay* indicators share the
price axis, *momentum* oscillators occupy a separate pane, *volume* indicators
weight movement by how much traded, *volatility* indicators measure the size of
movement, *cycle* indicators measure its rhythm, and *returns* restate price on
a percentage scale. Two further groups are not chart placements at all:
*statistics* summarise a window of values, and *patterns* score the shape of
recent bars. Each group is a subpackage (`polars_talibs.overlay`,
`polars_talibs.momentum`, `polars_talibs.volume`, `polars_talibs.volatility`,
`polars_talibs.cycle`, `polars_talibs.returns`, `polars_talibs.statistic`,
`polars_talibs.pattern`), and every public indicator is also re-exported from the
package root.

The reference is organized as an index and shared conventions, followed by ten
focused formula pages.

## Detailed Reference Pages

| Page | Covers | Count |
| ---- | ------ | ----- |
| [Moving averages](indicators-overlays-averages.md) | Moving, adaptive, and dispatched averages | 16 |
| [Price overlays](indicators-overlays-price.md) | Bands, channels, stops, midpoints, and price transforms | 13 |
| [Momentum oscillators](indicators-momentum-oscillators.md) | RSI-style, range, and bar oscillators | 11 |
| [Trend and direction](indicators-momentum-trend.md) | MACD, directional movement, Aroon, and Vortex | 13 |
| [Other momentum](indicators-momentum-other.md) | Rate-of-change, price oscillators, and related measures | 18 |
| [Volume and returns](indicators-volume-returns.md) | Volume indicators (13) and return measures (3) | 16 |
| [Volatility and cycle](indicators-volatility-cycle.md) | Volatility (6) and Hilbert/cycle indicators (7) | 13 |
| [Statistics](indicators-statistics.md) | Dispersion, correlation, and linear regression | 10 |
| [Candlestick patterns](patterns.md) | Overview, candle settings, warm-ups, and output codes | 61 |
| [Candlestick pattern formulas](patterns-reference.md) | Formal geometric/math definitions for all 61 patterns | 61 |

The conventions below apply to every page.

## Master Indicator Index

Every indicator listed in the table below is implemented.

| Short Name | Full Name | Module | Inputs | Output |
| ---------- | --------- | ------ | ------ | ------ |
| `sma` | Simple Moving Average | `overlay.ma` | one column | one `Float64` column |
| `wma` | Weighted Moving Average | `overlay.ma` | one column | one `Float64` column |
| `ema` | Exponential Moving Average | `overlay.ma` | one column | one `Float64` column |
| `dema` | Double Exponential Moving Average | `overlay.ma` | one column | one `Float64` column |
| `tema` | Triple Exponential Moving Average | `overlay.ma` | one column | one `Float64` column |
| `trima` | Triangular Moving Average | `overlay.ma` | one column | one `Float64` column |
| `t3` | Tillson T3 Moving Average | `overlay.ma` | one column | one `Float64` column |
| `hma` | Hull Moving Average | `overlay.ma` | one column | one `Float64` column |
| `zlema` | Zero-Lag Exponential Moving Average | `overlay.ma` | one column | one `Float64` column |
| `wilders` | Wilder's Smoothing Moving Average | `overlay.ma` | one column | one `Float64` column |
| `vwma` | Volume Weighted Moving Average | `overlay.ma` | close, volume | one `Float64` column |
| `kama` | Kaufman Adaptive Moving Average | `overlay.adaptive` | one column | one `Float64` column |
| `vidya` | Variable Index Dynamic Average | `overlay.adaptive` | one column | one `Float64` column |
| `mama` | MESA Adaptive Moving Average (`mama`/`fama`) | `overlay.adaptive` | one column | struct of two `Float64` fields |
| `ma` | Moving Average (dispatched) | `overlay.dispatch` | one column | one `Float64` column |
| `mavp` | Moving Average with Variable Period | `overlay.dispatch` | values, periods | one `Float64` column |
| `midpoint` | Midpoint over Period | `overlay.midpoint` | one column | one `Float64` column |
| `midprice` | Midpoint Price over Period | `overlay.midpoint` | high, low | one `Float64` column |
| `avgprice` | Average Price | `overlay.transform` | open, high, low, close | one `Float64` column |
| `medprice` | Median Price | `overlay.transform` | high, low | one `Float64` column |
| `typprice` | Typical Price | `overlay.transform` | high, low, close | one `Float64` column |
| `wclprice` | Weighted Close Price | `overlay.transform` | high, low, close | one `Float64` column |
| `bbands` | Bollinger Bands | `overlay.bands` | one column | struct of three `Float64` fields |
| `donchian` | Donchian Channels | `overlay.channels` | high, low | struct of three `Float64` fields |
| `keltner` | Keltner Channels | `overlay.channels` | high, low, close | struct of three `Float64` fields |
| `sar` | Parabolic Stop and Reverse | `overlay.sar` | high, low | one `Float64` column |
| `sarext` | Parabolic SAR — Extended | `overlay.sar` | high, low | one `Float64` column |
| `supertrend` | Supertrend | `overlay.supertrend` | high, low, close | struct of `Float64` and `Int8` |
| `ichimoku` | Ichimoku Kinko Hyo (Ichimoku Cloud) | `overlay.ichimoku` | high, low, close | struct of five `Float64` fields |
| `rsi` | Relative Strength Index | `momentum.rsi` | one column | one `Float64` column |
| `cmo` | Chande Momentum Oscillator | `momentum.rsi` | one column | one `Float64` column |
| `mfi` | Money Flow Index | `momentum.mfi` | high, low, close, volume | one `Float64` column |
| `stoch` | Stochastic Oscillator (Slow) | `momentum.stoch` | high, low, close | struct of two `Float64` fields |
| `stochf` | Stochastic Fast Oscillator | `momentum.stoch` | high, low, close | struct of two `Float64` fields |
| `stochrsi` | Stochastic Relative Strength Index | `momentum.stoch` | one column | struct of two `Float64` fields |
| `willr` | Williams %R | `momentum.stoch` | high, low, close | one `Float64` column |
| `cci` | Commodity Channel Index | `momentum.cci` | high, low, close | one `Float64` column |
| `macd` | Moving Average Convergence/Divergence | `momentum.macd` | one column | struct of three `Float64` fields |
| `macdext` | MACD with Controllable MA Type | `momentum.macd` | one column | struct of three `Float64` fields |
| `macdfix` | MACD Fixed 12/26 | `momentum.macd` | one column | struct of three `Float64` fields |
| `adx` | Average Directional Movement Index | `momentum.adx` | high, low, close | struct of three `Float64` fields |
| `adxr` | Average Directional Movement Index Rating | `momentum.adx` | high, low, close | one `Float64` column |
| `dx` | Directional Movement Index | `momentum.adx` | high, low, close | one `Float64` column |
| `plus_di` | Plus Directional Indicator (+DI) | `momentum.adx` | high, low, close | one `Float64` column |
| `minus_di` | Minus Directional Indicator (-DI) | `momentum.adx` | high, low, close | one `Float64` column |
| `plus_dm` | Plus Directional Movement (+DM) | `momentum.adx` | high, low | one `Float64` column |
| `minus_dm` | Minus Directional Movement (-DM) | `momentum.adx` | high, low | one `Float64` column |
| `aroon` | Aroon Indicator | `momentum.aroon` | high, low | struct of two `Float64` fields |
| `aroonosc` | Aroon Oscillator | `momentum.aroon` | high, low | one `Float64` column |
| `bop` | Balance of Power | `momentum.bop` | open, high, low, close | one `Float64` column |
| `mom` | Momentum | `momentum.roc` | one column | one `Float64` column |
| `roc` | Rate of Change (percentage) | `momentum.roc` | one column | one `Float64` column |
| `rocp` | Rate of Change Percentage (decimal) | `momentum.roc` | one column | one `Float64` column |
| `rocr` | Rate of Change Ratio | `momentum.roc` | one column | one `Float64` column |
| `rocr100` | Rate of Change Ratio 100 Scale | `momentum.roc` | one column | one `Float64` column |
| `apo` | Absolute Price Oscillator | `momentum.price_oscillator` | one column | one `Float64` column |
| `ppo` | Percentage Price Oscillator | `momentum.price_oscillator` | one column | one `Float64` column |
| `pvo` | Percentage Volume Oscillator | `momentum.price_oscillator` | one column | one `Float64` column |
| `trix` | 1-Period Rate of Change of Triple Smooth EMA | `momentum.trix` | one column | one `Float64` column |
| `ultosc` | Ultimate Oscillator | `momentum.ultosc` | high, low, close | one `Float64` column |
| `dpo` | Detrended Price Oscillator | `momentum.dpo` | one column | one `Float64` column |
| `kst` | Know Sure Thing | `momentum.kst` | one column | struct of two `Float64` fields |
| `stc` | Schaff Trend Cycle | `momentum.stc` | one column | one `Float64` column |
| `tsi` | True Strength Index | `momentum.tsi` | one column | one `Float64` column |
| `ao` | Awesome Oscillator | `momentum.awesome` | high, low | one `Float64` column |
| `mass` | Mass Index | `momentum.mass` | high, low | one `Float64` column |
| `vortex` | Vortex Indicator | `momentum.vortex` | high, low, close | struct of two `Float64` fields |
| `fisher` | Fisher Transform | `momentum.fisher` | high, low | struct of two `Float64` fields |
| `fosc` | Forecast Oscillator | `momentum.fosc` | one column | one `Float64` column |
| `qstick` | Chande Qstick | `momentum.qstick` | open, close | one `Float64` column |
| `vhf` | Vertical Horizontal Filter | `momentum.vhf` | one column | one `Float64` column |
| `ad` | Chaikin Accumulation/Distribution Line | `volume.flow` | high, low, close, volume | one `Float64` column |
| `adosc` | Chaikin Accumulation/Distribution Oscillator | `volume.flow` | high, low, close, volume | one `Float64` column |
| `cmf` | Chaikin Money Flow | `volume.flow` | high, low, close, volume | one `Float64` column |
| `wad` | Williams Accumulation/Distribution | `volume.flow` | high, low, close | one `Float64` column |
| `kvo` | Klinger Volume Oscillator | `volume.klinger` | high, low, close, volume | one `Float64` column |
| `obv` | On Balance Volume | `volume.flow` | close, volume | one `Float64` column |
| `fi` | Force Index | `volume.pressure` | close, volume | one `Float64` column |
| `vpt` | Volume-Price Trend | `volume.pressure` | close, volume | one `Float64` column |
| `nvi` | Negative Volume Index | `volume.pressure` | close, volume | one `Float64` column |
| `pvi` | Positive Volume Index | `volume.pressure` | close, volume | one `Float64` column |
| `eom` | Ease of Movement | `volume.pressure` | high, low, volume | one `Float64` column |
| `marketfi` | Market Facilitation Index | `volume.pressure` | high, low, volume | one `Float64` column |
| `vwap` | Volume Weighted Average Price | `volume.vwap` | high, low, close, volume | one `Float64` column |
| `true_range` | True Range | `volatility.atr` | high, low, close | one `Float64` column |
| `atr` | Average True Range | `volatility.atr` | high, low, close | one `Float64` column |
| `natr` | Normalized Average True Range | `volatility.atr` | high, low, close | one `Float64` column |
| `ulcer` | Ulcer Index | `volatility.ulcer` | one column | one `Float64` column |
| `cvi` | Chaikin's Volatility Index | `volatility.historical` | high, low | one `Float64` column |
| `annualized_volatility` | Annualized Historical Volatility | `volatility.historical` | one column | one `Float64` column |
| `ht_dcperiod` | Hilbert Transform — Dominant Cycle Period | `cycle.hilbert` | one column | one `Float64` column |
| `ht_dcphase` | Hilbert Transform — Dominant Cycle Phase | `cycle.hilbert` | one column | one `Float64` column |
| `ht_trendline` | Hilbert Transform — Instantaneous Trendline | `cycle.hilbert` | one column | one `Float64` column |
| `ht_phasor` | Hilbert Transform — Phasor Components | `cycle.hilbert` | one column | struct of two `Float64` fields |
| `ht_sine` | Hilbert Transform — SineWave | `cycle.hilbert` | one column | struct of two `Float64` fields |
| `ht_trendmode` | Hilbert Transform — Trend vs Cycle Mode | `cycle.hilbert` | one column | one `Int8` column |
| `msw` | MESA Sine Wave | `cycle.msw` | one column | struct of two `Float64` fields |
| `daily_return` | Daily Simple Return | `returns.performance` | one column | one `Float64` column |
| `daily_log_return` | Daily Logarithmic Return | `returns.performance` | one column | one `Float64` column |
| `cumulative_return` | Cumulative Return | `returns.performance` | one column | one `Float64` column |
| `var` | Variance (Population) | `statistic.dispersion` | one column | one `Float64` column |
| `stddev` | Standard Deviation (Population, scaled) | `statistic.dispersion` | one column | one `Float64` column |
| `zscore` | Standard Score (Z-Score) | `statistic.dispersion` | one column | one `Float64` column |
| `correl` | Pearson's Correlation Coefficient | `statistic.correlation` | two columns | one `Float64` column |
| `beta` | Beta (Systematic Risk / Return Slope) | `statistic.correlation` | asset, market | one `Float64` column |
| `linearreg` | Linear Regression | `statistic.regression` | one column | one `Float64` column |
| `linearreg_angle` | Linear Regression Angle | `statistic.regression` | one column | one `Float64` column |
| `linearreg_intercept` | Linear Regression Intercept | `statistic.regression` | one column | one `Float64` column |
| `linearreg_slope` | Linear Regression Slope | `statistic.regression` | one column | one `Float64` column |
| `tsf` | Time Series Forecast | `statistic.regression` | one column | one `Float64` column |
| `cdl*` (61 recognisers) | Candlestick Pattern Recognisers | `pattern.*` | open, high, low, close | one `Int32` column |

Total: **110 technical indicators** plus **61 candlestick pattern recognisers** (171 functions). Detailed formulas are in the topic pages listed above.

## Shared Conventions

- **Input forms.** Each indicator accepts a column name (`str`) or a `pl.Expr`,
  and always returns a `pl.Expr`, so it composes inside `select`/`with_columns`
  and runs lazily. Series and frame inputs are not supported: passing a
  `pl.Series`, `pl.DataFrame`, or `pl.LazyFrame` raises `TypeError`. Evaluate
  the expression on a frame when an eager result is needed, for example
  `values.to_frame("close").select(sma("close", 3)).to_series()`.
- **Notation.** Throughout the reference pages: $t$ is the zero-indexed row
  (bar) index, $n$ is `window`, $P_t$ is a generic input series, and
  $O_t, H_t, L_t, C_t, V_t$ are the bar's open, high, low, close, and volume.
  Angles explicitly carry `^\circ` when in degrees and no degree symbol when in
  radians.
- **Warm-up.** Every indicator emits exactly the TA-Lib lookback (or the
  documented library lookback for non-TA-Lib indicators) as leading nulls:

  | Indicator | Leading nulls |
  | --------- | ------------- |
  | `bop`, `ad`, `obv`, `vpt`, `nvi`, `cumulative_return` | none |
  | `pvi`, `wad`, `marketfi` | none |
  | `avgprice`, `medprice`, `typprice`, `wclprice` | none |
  | `sma`, `wma`, `ema`, `bbands`, `cci`, `donchian`, `midpoint`, `midprice`, `trima`, `willr` | `window - 1` |
  | `wilders`, `vwma`, `qstick` | `window - 1` |
  | `fisher` (`fisher`), `msw` | `window - 1` |
  | `vidya` | `long_period - 1` |
  | `hma` | `window + int(sqrt(window)) - 2` |
  | `zlema` | `(window - 1) // 2 + window - 1` |
  | `cvi` | `2 * window - 1` |
  | `plus_dm`, `minus_dm` | `window - 1` |
  | `cmf`, `vwap` | `window - 1` |
  | `ao` | `slow_period - 1` |
  | `dema` | `2 * (window - 1)` |
  | `tema` | `3 * (window - 1)` |
  | `t3` | `6 * (window - 1)` |
  | `trix` | `3 * (window - 1) + 1` |
  | `true_range` | `1` |
  | `sar`, `sarext` | `1` |
  | `daily_return`, `daily_log_return` | `1` |
  | `rsi`, `cmo`, `mfi`, `atr`, `natr`, `supertrend`, `kama`, `mom`, `roc`, `rocp`, `rocr`, `rocr100` | `window` |
  | `aroon`, `aroonosc`, `dx` | `window` |
  | `fi`, `eom`, `vortex` | `window` |
  | `fosc`, `vhf`, `annualized_volatility` | `window` |
  | `kvo` | `slow_period` |
  | `ulcer` | `2 * (window - 1)` |
  | `dpo` | `max(window - 1, window // 2 + 1)` |
  | `tsi` | `slow_period + fast_period - 1` |
  | `mass` | `2 * (fast_period - 1) + slow_period - 1` |
  | `adx` (`plus_di`, `minus_di`) | `window` |
  | `adx` (`adx`) | `2 * window - 1` |
  | `adxr` | `3 * window - 2` |
  | `stoch` | `(fastk_period - 1) + (slowk_period - 1) + (slowd_period - 1)` |
  | `stochf` | `(fastk_period - 1) + (fastd_period - 1)` |
  | `stochrsi` | `window + (fastk_period - 1) + (fastd_period - 1)` |
  | `macd`, `macdfix` | `(slow_period - 1) + (signal_period - 1)` |
  | `macdext`, `apo`, `ppo`, `pvo` | the chosen averages' own lookbacks |
  | `adosc` | `slow_period - 1` |
  | `ultosc` | `max(short, medium, long)` |
  | `mavp` | `max_period - 1` |
  | `ht_dcperiod`, `ht_phasor`, `mama` | `32` |
  | `ht_dcphase`, `ht_sine`, `ht_trendmode`, `ht_trendline` | `63` |
  | `keltner` | per field; see [price overlays](indicators-overlays-price.md) |
  | `ichimoku` | per field; see [price overlays](indicators-overlays-price.md) |
  | `kst` | per field; see [other momentum](indicators-momentum-other.md) |
  | `fisher` | per field; `window - 1` and `window` |
  | `stc` | the chained averages' own lookbacks |
  | `var`, `stddev`, `zscore`, `correl`, `linearreg`, `linearreg_angle`, `linearreg_intercept`, `linearreg_slope`, `tsf` | `window - 1` |
  | `beta` | `window` |
  | `cdl*` | per pattern; see [candlestick patterns](patterns.md) |

  There is no `min_periods` parameter, so a simple and an exponential moving
  average of the same window line up row for row.
- **Multi-field outputs follow TA-Lib's emission.** Where TA-Lib produces a
  struct's fields from one function, they start on the same row: this holds back
  `stoch`'s `k` until `d` exists, and `macd`'s `macd` line until its `signal`
  exists. Where the fields correspond to *separate* TA-Lib functions with
  different lookbacks, they keep their own warm-ups rather than discarding good
  data — `adx`'s `plus_di` and `minus_di` start `window - 1` rows before `adx`.
  `donchian` and `ichimoku` likewise let each field reflect only the inputs it
  actually depends on.
- **Nulls.** A null input never silently disappears. See the null handling notes
  under each indicator for the exact rule.
- **Output dtype.** Always `Float64` (including for integer inputs), except
  `supertrend.direction` (`Int8`), `ht_trendmode` (`Int8`), and `cdl*`
  (`Int32`).
- **Insufficient data.** If the input is shorter than the warm-up length, the
  whole result is null.
