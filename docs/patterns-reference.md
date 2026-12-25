# Candlestick Pattern Mathematical Reference

Formal geometric/mathematical recognition conditions for all 61 candlestick
pattern recognisers in `polars_talibs.pattern`. For output codes, warm-up
rules, penetration defaults, and usage examples, see [patterns.md](patterns.md).

## Shared Notation & Thresholds

For bar $t$ with open $O_t$, high $H_t$, low $L_t$, and close $C_t$:

- Real body: $B_t = |C_t - O_t|$
- High-low range: $R_t = H_t - L_t$
- Body bounds: $\mathrm{top}_t = \max(O_t, C_t)$, $\mathrm{bot}_t = \min(O_t, C_t)$
- Upper shadow: $U_t = H_t - \mathrm{top}_t$; lower shadow: $S_t = \mathrm{bot}_t - L_t$
- Color: $\mathrm{W}_t \iff C_t \ge O_t$ (white/bullish), $\mathrm{B}_t^{\mathrm{c}} \iff C_t < O_t$ (black/bearish); $c_t \in \{+1, -1\}$
- Real-body gap up: $\mathrm{gap}^+_{\mathrm{body}}(t, t-1) \iff \mathrm{bot}_t > \mathrm{top}_{t-1}$
- Real-body gap down: $\mathrm{gap}^-_{\mathrm{body}}(t, t-1) \iff \mathrm{top}_t < \mathrm{bot}_{t-1}$
- High-low gap up: $\mathrm{gap}^+(t, t-1) \iff L_t > H_{t-1}$
- High-low gap down: $\mathrm{gap}^-(t, t-1) \iff H_t < L_{t-1}$
- Midpoint of body: $M_t = \frac{O_t + C_t}{2}$

Rolling threshold predicates (averaged strictly over **prior** bars, matching
TA-Lib's `CandleSettings`):

- $\mathrm{Long}(t): B_t > \overline{B}_{t,10}$ (10-bar avg body × 1.0)
- $\mathrm{VeryLong}(t): B_t > 3\,\overline{B}_{t,10}$ (10-bar avg body × 3.0)
- $\mathrm{Short}(t): B_t < \overline{B}_{t,10}$ (10-bar avg body × 1.0)
- $\mathrm{Doji}(t): B_t \le 0.1\,\overline{R}_{t,10}$ (10-bar avg range × 0.1)
- $\mathrm{LongU}(t): U_t > B_t$, $\mathrm{LongS}(t): S_t > B_t$ (`SHADOW_LONG`)
- $\mathrm{VLongU}(t): U_t > 2B_t$, $\mathrm{VLongS}(t): S_t > 2B_t$ (`SHADOW_VERY_LONG`)
- $\mathrm{ShortU}(t): U_t < \overline{\mathrm{Sh}}_{t,10}$, $\mathrm{ShortS}(t): S_t < \overline{\mathrm{Sh}}_{t,10}$ (`SHADOW_SHORT`, avg of $(U+S)/2$ over 10 bars)
- $\mathrm{VShortU}(t): U_t < 0.1\,\overline{R}_{t,10}$, $\mathrm{VShortS}(t): S_t < 0.1\,\overline{R}_{t,10}$ (`SHADOW_VERY_SHORT`)
- $\mathrm{Near}(x, y, t): |x - y| \le 0.2\,\overline{R}_{t,5}$
- $\mathrm{Far}(x, y, t): |x - y| \ge 0.6\,\overline{R}_{t,5}$
- $\mathrm{Equal}(x, y, t): |x - y| \le 0.05\,\overline{R}_{t,5}$

> **Trend-context note.** None of the recognisers in `polars_talibs.pattern`
> evaluate the prior trend; where traditional candlestick literature mentions
> "in an uptrend" or "in a downtrend," that condition is omitted by design.

**Primary Reference for all patterns.** Steve Nison, *Japanese Candlestick
Charting Techniques* (2nd ed., 2001); Gregory Morris, *Candlestick Charting
Explained* (3rd ed., 2006); TA-Lib `ta_CDL*.c`.

---

## Doji Family (Single-Bar)

### `CDLDOJI` — Doji
- **Warm-up:** 10 | **Output:** `+100`
- **Formula:**
  $$\mathrm{Doji}(t)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLDOJI` (`ta_CDLDOJI.c`).

### `CDLDRAGONFLYDOJI` — Dragonfly Doji
- **Warm-up:** 10 | **Output:** `+100`
- **Formula:**
  $$\mathrm{Doji}(t) \land \mathrm{VShortU}(t) \land S_t > 0.1\,\overline{R}_{t,10}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLDRAGONFLYDOJI` (`ta_CDLDRAGONFLYDOJI.c`).

### `CDLGRAVESTONEDOJI` — Gravestone Doji
- **Warm-up:** 10 | **Output:** `+100`
- **Formula:**
  $$\mathrm{Doji}(t) \land \mathrm{VShortS}(t) \land U_t > 0.1\,\overline{R}_{t,10}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLGRAVESTONEDOJI` (`ta_CDLGRAVESTONEDOJI.c`).

### `CDLLONGLEGGEDDOJI` — Long Legged Doji
- **Warm-up:** 10 | **Output:** `+100`
- **Formula:**
  $$\mathrm{Doji}(t) \land \left(\mathrm{LongU}(t) \lor \mathrm{LongS}(t)\right)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLLONGLEGGEDDOJI` (`ta_CDLLONGLEGGEDDOJI.c`).

### `CDLRICKSHAWMAN` — Rickshaw Man
- **Warm-up:** 10 | **Output:** `+100`
- **Formula:**
  $$\mathrm{Doji}(t) \land \mathrm{LongU}(t) \land \mathrm{LongS}(t) \land \mathrm{Near}\!\left(M_t,\ \frac{H_t+L_t}{2},\ t\right)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLRICKSHAWMAN` (`ta_CDLRICKSHAWMAN.c`).

### `CDLTAKURI` — Takuri (Dragonfly Doji with Very Long Lower Shadow)
- **Warm-up:** 10 | **Output:** `+100`
- **Formula:**
  $$\mathrm{Doji}(t) \land \mathrm{VShortU}(t) \land \mathrm{VLongS}(t)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLTAKURI` (`ta_CDLTAKURI.c`).

---

## Single-Bar Candles

### `CDLBELTHOLD` — Belt-hold
- **Warm-up:** 10 | **Output:** `+100` (bullish), `-100` (bearish)
- **Formula:**
  $$\mathrm{Long}(t) \land \left[\left(\mathrm{W}_t \land \mathrm{VShortS}(t)\right) \lor \left(\mathrm{B}_t^{\mathrm{c}} \land \mathrm{VShortU}(t)\right)\right]$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLBELTHOLD` (`ta_CDLBELTHOLD.c`).

### `CDLCLOSINGMARUBOZU` — Closing Marubozu
- **Warm-up:** 10 | **Output:** `+100` (white), `-100` (black)
- **Formula:**
  $$\mathrm{Long}(t) \land \left[\left(\mathrm{W}_t \land \mathrm{VShortU}(t)\right) \lor \left(\mathrm{B}_t^{\mathrm{c}} \land \mathrm{VShortS}(t)\right)\right]$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLCLOSINGMARUBOZU` (`ta_CDLCLOSINGMARUBOZU.c`).

### `CDLHAMMER` — Hammer
- **Warm-up:** 11 | **Output:** `+100`
- **Formula:**
  $$\mathrm{Short}(t) \land \mathrm{LongS}(t) \land \mathrm{VShortU}(t) \land \mathrm{bot}_t \le L_{t-1}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLHAMMER` (`ta_CDLHAMMER.c`).

### `CDLHANGINGMAN` — Hanging Man
- **Warm-up:** 11 | **Output:** `-100`
- **Formula:**
  $$\mathrm{Short}(t) \land \mathrm{LongS}(t) \land \mathrm{VShortU}(t) \land \mathrm{bot}_t \ge H_{t-1}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLHANGINGMAN` (`ta_CDLHANGINGMAN.c`).

### `CDLHIGHWAVE` — High-Wave Candle
- **Warm-up:** 10 | **Output:** `±100` (sign = $c_t$)
- **Formula:**
  $$\mathrm{Short}(t) \land \mathrm{VLongU}(t) \land \mathrm{VLongS}(t)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLHIGHWAVE` (`ta_CDLHIGHWAVE.c`).

### `CDLINVERTEDHAMMER` — Inverted Hammer
- **Warm-up:** 11 | **Output:** `+100`
- **Formula:**
  $$\mathrm{Short}(t) \land \mathrm{LongU}(t) \land \mathrm{VShortS}(t) \land \mathrm{gap}^-_{\mathrm{body}}(t, t-1)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLINVERTEDHAMMER` (`ta_CDLINVERTEDHAMMER.c`).

### `CDLLONGLINE` — Long Line Candle
- **Warm-up:** 10 | **Output:** `±100` (sign = $c_t$)
- **Formula:**
  $$\mathrm{Long}(t) \land \mathrm{ShortU}(t) \land \mathrm{ShortS}(t)$$
- **Source / Reference.** Morris (2006); TA-Lib `CDLLONGLINE` (`ta_CDLLONGLINE.c`).

### `CDLMARUBOZU` — Marubozu
- **Warm-up:** 10 | **Output:** `±100` (sign = $c_t$)
- **Formula:**
  $$\mathrm{Long}(t) \land \mathrm{VShortU}(t) \land \mathrm{VShortS}(t)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLMARUBOZU` (`ta_CDLMARUBOZU.c`).

### `CDLSHOOTINGSTAR` — Shooting Star
- **Warm-up:** 11 | **Output:** `-100`
- **Formula:**
  $$\mathrm{Short}(t) \land \mathrm{LongU}(t) \land \mathrm{VShortS}(t) \land \mathrm{gap}^+_{\mathrm{body}}(t, t-1)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLSHOOTINGSTAR` (`ta_CDLSHOOTINGSTAR.c`).

### `CDLSHORTLINE` — Short Line Candle
- **Warm-up:** 10 | **Output:** `±100` (sign = $c_t$)
- **Formula:**
  $$\mathrm{Short}(t) \land \mathrm{ShortU}(t) \land \mathrm{ShortS}(t)$$
- **Source / Reference.** Morris (2006); TA-Lib `CDLSHORTLINE` (`ta_CDLSHORTLINE.c`).

### `CDLSPINNINGTOP` — Spinning Top
- **Warm-up:** 10 | **Output:** `±100` (sign = $c_t$)
- **Formula:**
  $$\mathrm{Short}(t) \land U_t > B_t \land S_t > B_t$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLSPINNINGTOP` (`ta_CDLSPINNINGTOP.c`).

---

## Two-Bar Patterns

### `CDLCOUNTERATTACK` — Counterattack
- **Warm-up:** 11 | **Output:** `±100` (sign = $c_t$)
- **Formula:**
  $$c_t = -c_{t-1} \land \mathrm{Long}(t-1) \land \mathrm{Long}(t) \land \mathrm{Equal}(C_t, C_{t-1}, t)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLCOUNTERATTACK` (`ta_CDLCOUNTERATTACK.c`).

### `CDLDARKCLOUDCOVER` — Dark Cloud Cover
- **Warm-up:** 11 | **Output:** `-100` | **Penetration:** $\pi = 0.5$
- **Formula:**
  $$\mathrm{W}_{t-1} \land \mathrm{Long}(t-1) \land \mathrm{B}_t^{\mathrm{c}} \land O_t > H_{t-1} \land C_t > O_{t-1} \land C_t < C_{t-1} - \pi B_{t-1}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLDARKCLOUDCOVER` (`ta_CDLDARKCLOUDCOVER.c`).

### `CDLDOJISTAR` — Doji Star
- **Warm-up:** 11 | **Output:** `-100` (after white), `+100` (after black)
- **Formula:**
  $$\mathrm{Long}(t-1) \land \mathrm{Doji}(t) \land \left[\left(\mathrm{W}_{t-1} \land \mathrm{gap}^+_{\mathrm{body}}(t, t-1)\right) \lor \left(\mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{gap}^-_{\mathrm{body}}(t, t-1)\right)\right]$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLDOJISTAR` (`ta_CDLDOJISTAR.c`).

### `CDLENGULFING` — Engulfing Pattern
- **Warm-up:** 2 | **Output:** `+100` (bullish), `-100` (bearish)
- **Formula:**
  $$c_t = -c_{t-1} \land \left[\left(O_t \le C_{t-1} \land C_t > O_{t-1}\right)_{\text{bull}} \lor \left(O_t \ge C_{t-1} \land C_t < O_{t-1}\right)_{\text{bear}}\right]$$
  (at least one edge strictly exceeds the prior body).
- **Source / Reference.** Nison (2001); TA-Lib `CDLENGULFING` (`ta_CDLENGULFING.c`).

### `CDLHARAMI` — Harami Pattern
- **Warm-up:** 11 | **Output:** `±100` (sign = $-c_{t-1}$)
- **Formula:**
  $$\mathrm{Long}(t-1) \land \mathrm{Short}(t) \land \mathrm{top}_t \le \mathrm{top}_{t-1} \land \mathrm{bot}_t \ge \mathrm{bot}_{t-1} \land B_t < B_{t-1}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLHARAMI` (`ta_CDLHARAMI.c`).

### `CDLHARAMICROSS` — Harami Cross Pattern
- **Warm-up:** 11 | **Output:** `±100` (sign = $-c_{t-1}$)
- **Formula:**
  $$\mathrm{Long}(t-1) \land \mathrm{Doji}(t) \land \mathrm{top}_t \le \mathrm{top}_{t-1} \land \mathrm{bot}_t \ge \mathrm{bot}_{t-1}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLHARAMICROSS` (`ta_CDLHARAMICROSS.c`).

### `CDLHOMINGPIGEON` — Homing Pigeon
- **Warm-up:** 11 | **Output:** `+100`
- **Formula:**
  $$\mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{Long}(t-1) \land \mathrm{B}_t^{\mathrm{c}} \land \mathrm{Short}(t) \land H_t^{\mathrm{body}} \le O_{t-1} \land L_t^{\mathrm{body}} \ge C_{t-1}$$
  i.e., $O_t < O_{t-1} \land C_t > C_{t-1}$.
- **Source / Reference.** Morris (2006); TA-Lib `CDLHOMINGPIGEON` (`ta_CDLHOMINGPIGEON.c`).

### `CDLINNECK` — In-Neck Pattern
- **Warm-up:** 11 | **Output:** `-100`
- **Formula:**
  $$\mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{Long}(t-1) \land \mathrm{W}_t \land O_t < L_{t-1} \land C_t \le C_{t-1} + 0.05\,\overline{R}_{t,5} \land C_t \ge C_{t-1}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLINNECK` (`ta_CDLINNECK.c`).

### `CDLKICKING` — Kicking
- **Warm-up:** 11 | **Output:** `±100` (sign = $c_t$)
- **Formula:**
  $$\mathrm{Marubozu}(t-1) \land \mathrm{Marubozu}(t) \land c_t = -c_{t-1} \land \left[\left(\mathrm{W}_t \land \mathrm{gap}^+(t, t-1)\right) \lor \left(\mathrm{B}_t^{\mathrm{c}} \land \mathrm{gap}^-(t, t-1)\right)\right]$$
- **Source / Reference.** Morris (2006); TA-Lib `CDLKICKING` (`ta_CDLKICKING.c`).

### `CDLKICKINGBYLENGTH` — Kicking, by the Longer Marubozu
- **Warm-up:** 11 | **Output:** `±100` (sign of the marubozu with larger $B$)
- **Formula:**
  Same formation as `CDLKICKING`, with output sign $+100$ if the white marubozu
  has larger body $B$, else $-100$.
- **Source / Reference.** Morris (2006); TA-Lib `CDLKICKINGBYLENGTH` (`ta_CDLKICKINGBYLENGTH.c`).

### `CDLMATCHINGLOW` — Matching Low
- **Warm-up:** 6 | **Output:** `+100`
- **Formula:**
  $$\mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{B}_t^{\mathrm{c}} \land \mathrm{Equal}(C_t, C_{t-1}, t)$$
- **Source / Reference.** Morris (2006); TA-Lib `CDLMATCHINGLOW` (`ta_CDLMATCHINGLOW.c`).

### `CDLONNECK` — On-Neck Pattern
- **Warm-up:** 11 | **Output:** `-100`
- **Formula:**
  $$\mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{Long}(t-1) \land \mathrm{W}_t \land O_t < L_{t-1} \land \mathrm{Equal}(C_t, L_{t-1}, t)$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLONNECK` (`ta_CDLONNECK.c`).

### `CDLPIERCING` — Piercing Pattern
- **Warm-up:** 11 | **Output:** `+100`
- **Formula:**
  $$\mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{Long}(t-1) \land \mathrm{W}_t \land \mathrm{Long}(t) \land O_t < L_{t-1} \land C_t > M_{t-1} \land C_t < O_{t-1}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLPIERCING` (`ta_CDLPIERCING.c`).

### `CDLSEPARATINGLINES` — Separating Lines
- **Warm-up:** 11 | **Output:** `±100` (sign = $c_t$)
- **Formula:**
  $$c_t = -c_{t-1} \land \mathrm{Equal}(O_t, O_{t-1}, t) \land \mathrm{BeltHold}(t)$$
- **Source / Reference.** Morris (2006); TA-Lib `CDLSEPARATINGLINES` (`ta_CDLSEPARATINGLINES.c`).

### `CDLTHRUSTING` — Thrusting Pattern
- **Warm-up:** 11 | **Output:** `-100`
- **Formula:**
  $$\mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{Long}(t-1) \land \mathrm{W}_t \land O_t < L_{t-1} \land C_t > C_{t-1} + 0.05\,\overline{R}_{t,5} \land C_t \le M_{t-1}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLTHRUSTING` (`ta_CDLTHRUSTING.c`).

---

## Three-Bar Patterns

### `CDL2CROWS` — Two Crows
- **Warm-up:** 12 | **Output:** `-100`
- **Formula:**
  $$\mathrm{W}_{t-2} \land \mathrm{Long}(t-2) \land \mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{gap}^+_{\mathrm{body}}(t-1, t-2) \land \mathrm{B}_t^{\mathrm{c}} \land O_t \in [C_{t-1}, O_{t-1}] \land C_t \in (O_{t-2}, C_{t-2})$$
- **Source / Reference.** Nison (2001); TA-Lib `CDL2CROWS` (`ta_CDL2CROWS.c`).

### `CDL3BLACKCROWS` — Three Black Crows
- **Warm-up:** 13 | **Output:** `-100`
- **Formula:**
  $$\mathrm{B}_{t-2}^{\mathrm{c}} \land \mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{B}_t^{\mathrm{c}} \land \mathrm{VShortS}(t-2,t-1,t) \land C_t < C_{t-1} < C_{t-2} \land O_{t-1} \in [C_{t-2}, O_{t-2}] \land O_t \in [C_{t-1}, O_{t-1}] \land H_{t-3} > L_{t-2}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDL3BLACKCROWS` (`ta_CDL3BLACKCROWS.c`).

### `CDL3INSIDE` — Three Inside Up/Down
- **Warm-up:** 12 | **Output:** `+100` (up), `-100` (down)
- **Formula:**
  $$\mathrm{Harami}(t-1) \land \left[\left(\mathrm{W}_t \land C_t > O_{t-2}\right)_{\text{up}} \lor \left(\mathrm{B}_t^{\mathrm{c}} \land C_t < O_{t-2}\right)_{\text{down}}\right]$$
- **Source / Reference.** Morris (2006); TA-Lib `CDL3INSIDE` (`ta_CDL3INSIDE.c`).

### `CDL3OUTSIDE` — Three Outside Up/Down
- **Warm-up:** 3 | **Output:** `+100` (up), `-100` (down)
- **Formula:**
  $$\mathrm{Engulfing}(t-1) \land \left[\left(\mathrm{W}_t \land C_t > C_{t-1}\right)_{\text{up}} \lor \left(\mathrm{B}_t^{\mathrm{c}} \land C_t < C_{t-1}\right)_{\text{down}}\right]$$
- **Source / Reference.** Morris (2006); TA-Lib `CDL3OUTSIDE` (`ta_CDL3OUTSIDE.c`).

### `CDL3STARSINSOUTH` — Three Stars In The South
- **Warm-up:** 12 | **Output:** `+100`
- **Formula:**
  $$\mathrm{B}_{t-2}^{\mathrm{c}} \land \mathrm{Long}(t-2) \land \mathrm{LongS}(t-2) \land \mathrm{B}_{t-1}^{\mathrm{c}} \land B_{t-1} < B_{t-2} \land L_{t-1} > L_{t-2} \land \mathrm{B}_t^{\mathrm{c}} \land \mathrm{Short}(t) \land \mathrm{Marubozu}(t) \land H_t < H_{t-1} \land L_t > L_{t-1}$$
- **Source / Reference.** Morris (2006); TA-Lib `CDL3STARSINSOUTH` (`ta_CDL3STARSINSOUTH.c`).

### `CDL3WHITESOLDIERS` — Three Advancing White Soldiers
- **Warm-up:** 12 | **Output:** `+100`
- **Formula:**
  $$\mathrm{W}_{t-2,t-1,t} \land \mathrm{VShortU}(t-2,t-1,t) \land C_t > C_{t-1} > C_{t-2} \land O_{t-1} \in [O_{t-2}, C_{t-2}] \land O_t \in [O_{t-1}, C_{t-1}] \land B_{t-1}, B_t \text{ not } \ll B_{t-2}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDL3WHITESOLDIERS` (`ta_CDL3WHITESOLDIERS.c`).

### `CDLABANDONEDBABY` — Abandoned Baby
- **Warm-up:** 12 | **Output:** `+100` (bullish), `-100` (bearish) | **Penetration:** $\pi = 0.3$
- **Formula:**
  - **Bullish:** $\mathrm{B}_{t-2}^{\mathrm{c}} \land \mathrm{Long}(t-2) \land \mathrm{Doji}(t-1) \land \mathrm{gap}^-(t-1, t-2) \land \mathrm{W}_t \land \mathrm{gap}^+(t, t-1) \land C_t > C_{t-2} + \pi B_{t-2}$.
  - **Bearish:** $\mathrm{W}_{t-2} \land \mathrm{Long}(t-2) \land \mathrm{Doji}(t-1) \land \mathrm{gap}^+(t-1, t-2) \land \mathrm{B}_t^{\mathrm{c}} \land \mathrm{gap}^-(t, t-1) \land C_t < C_{t-2} - \pi B_{t-2}$.
- **Source / Reference.** Nison (2001); TA-Lib `CDLABANDONEDBABY` (`ta_CDLABANDONEDBABY.c`).

### `CDLADVANCEBLOCK` — Advance Block
- **Warm-up:** 12 | **Output:** `-100`
- **Formula:**
  Three consecutive white candles with rising closes ($C_t > C_{t-1} > C_{t-2}$),
  opens inside the prior body (within `NEAR`), first bar `Long`, progressively
  weakening bodies ($B_t < B_{t-1} < B_{t-2}$) and/or lengthening upper shadows.
- **Source / Reference.** Nison (2001); TA-Lib `CDLADVANCEBLOCK` (`ta_CDLADVANCEBLOCK.c`).

### `CDLEVENINGDOJISTAR` — Evening Doji Star
- **Warm-up:** 12 | **Output:** `-100` | **Penetration:** $\pi = 0.3$
- **Formula:**
  $$\mathrm{W}_{t-2} \land \mathrm{Long}(t-2) \land \mathrm{Doji}(t-1) \land \mathrm{gap}^+_{\mathrm{body}}(t-1, t-2) \land \mathrm{B}_t^{\mathrm{c}} \land C_t < C_{t-2} - \pi B_{t-2}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLEVENINGDOJISTAR` (`ta_CDLEVENINGDOJISTAR.c`).

### `CDLEVENINGSTAR` — Evening Star
- **Warm-up:** 12 | **Output:** `-100` | **Penetration:** $\pi = 0.3$
- **Formula:**
  $$\mathrm{W}_{t-2} \land \mathrm{Long}(t-2) \land \mathrm{Short}(t-1) \land \mathrm{gap}^+_{\mathrm{body}}(t-1, t-2) \land \mathrm{B}_t^{\mathrm{c}} \land C_t < C_{t-2} - \pi B_{t-2}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLEVENINGSTAR` (`ta_CDLEVENINGSTAR.c`).

### `CDLGAPSIDESIDEWHITE` — Up/Down-Gap Side-by-Side White Lines
- **Warm-up:** 7 | **Output:** `+100` (up-gap), `-100` (down-gap)
- **Formula:**
  Two white bars ($t-1, t$) gapping in the same direction relative to $t-2$,
  with $\mathrm{Near}(B_t, B_{t-1}, t)$ and $\mathrm{Equal}(O_t, O_{t-1}, t)$.
- **Source / Reference.** Nison (2001); TA-Lib `CDLGAPSIDESIDEWHITE` (`ta_CDLGAPSIDESIDEWHITE.c`).

### `CDLIDENTICAL3CROWS` — Identical Three Crows
- **Warm-up:** 12 | **Output:** `-100`
- **Formula:**
  $$\mathrm{B}_{t-2,t-1,t}^{\mathrm{c}} \land \mathrm{VShortS}(t-2,t-1,t) \land C_t < C_{t-1} < C_{t-2} \land \mathrm{Equal}(O_{t-1}, C_{t-2}, t) \land \mathrm{Equal}(O_t, C_{t-1}, t)$$
- **Source / Reference.** Morris (2006); TA-Lib `CDLIDENTICAL3CROWS` (`ta_CDLIDENTICAL3CROWS.c`).

### `CDLMORNINGDOJISTAR` — Morning Doji Star
- **Warm-up:** 12 | **Output:** `+100` | **Penetration:** $\pi = 0.3$
- **Formula:**
  $$\mathrm{B}_{t-2}^{\mathrm{c}} \land \mathrm{Long}(t-2) \land \mathrm{Doji}(t-1) \land \mathrm{gap}^-_{\mathrm{body}}(t-1, t-2) \land \mathrm{W}_t \land C_t > C_{t-2} + \pi B_{t-2}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLMORNINGDOJISTAR` (`ta_CDLMORNINGDOJISTAR.c`).

### `CDLMORNINGSTAR` — Morning Star
- **Warm-up:** 12 | **Output:** `+100` | **Penetration:** $\pi = 0.3$
- **Formula:**
  $$\mathrm{B}_{t-2}^{\mathrm{c}} \land \mathrm{Long}(t-2) \land \mathrm{Short}(t-1) \land \mathrm{gap}^-_{\mathrm{body}}(t-1, t-2) \land \mathrm{W}_t \land C_t > C_{t-2} + \pi B_{t-2}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLMORNINGSTAR` (`ta_CDLMORNINGSTAR.c`).

### `CDLSTALLEDPATTERN` — Stalled Pattern
- **Warm-up:** 12 | **Output:** `-100`
- **Formula:**
  Three white candles with rising closes ($C_t > C_{t-1} > C_{t-2}$), first two
  `Long`, second with `VShortU`, third `Short` and opening near $C_{t-1}$.
- **Source / Reference.** Nison (2001); TA-Lib `CDLSTALLEDPATTERN` (`ta_CDLSTALLEDPATTERN.c`).

### `CDLSTICKSANDWICH` — Stick Sandwich
- **Warm-up:** 7 | **Output:** `+100`
- **Formula:**
  $$\mathrm{B}_{t-2}^{\mathrm{c}} \land \mathrm{W}_{t-1} \land \mathrm{B}_t^{\mathrm{c}} \land L_{t-1} > C_{t-2} \land \mathrm{Equal}(C_t, C_{t-2}, t)$$
- **Source / Reference.** Morris (2006); TA-Lib `CDLSTICKSANDWICH` (`ta_CDLSTICKSANDWICH.c`).

### `CDLTASUKIGAP` — Tasuki Gap
- **Warm-up:** 7 | **Output:** `+100` (upside), `-100` (downside)
- **Formula:**
  - **Upside:** $\mathrm{W}_{t-2} \land \mathrm{W}_{t-1} \land \mathrm{gap}^+_{\mathrm{body}}(t-1, t-2) \land \mathrm{B}_t^{\mathrm{c}} \land \mathrm{Near}(B_{t-1}, B_t, t) \land O_t \in [O_{t-1}, C_{t-1}] \land C_t \in (C_{t-2}, O_{t-1})$.
  - **Downside:** mirror with $\mathrm{B}_{t-2}^{\mathrm{c}}, \mathrm{B}_{t-1}^{\mathrm{c}}, \mathrm{gap}^-_{\mathrm{body}}, \mathrm{W}_t$.
- **Source / Reference.** Nison (2001); TA-Lib `CDLTASUKIGAP` (`ta_CDLTASUKIGAP.c`).

### `CDLTRISTAR` — Tristar Pattern
- **Warm-up:** 12 | **Output:** `+100` (bullish), `-100` (bearish)
- **Formula:**
  $$\mathrm{Doji}(t-2) \land \mathrm{Doji}(t-1) \land \mathrm{Doji}(t)$$
  with middle doji gapping down (bullish `+100`) or up (bearish `-100`) in body
  relative to both neighbours.
- **Source / Reference.** Nison (2001); TA-Lib `CDLTRISTAR` (`ta_CDLTRISTAR.c`).

### `CDLUNIQUE3RIVER` — Unique 3 River
- **Warm-up:** 12 | **Output:** `+100`
- **Formula:**
  $$\mathrm{B}_{t-2}^{\mathrm{c}} \land \mathrm{Long}(t-2) \land \mathrm{B}_{t-1}^{\mathrm{c}} \land C_{t-1} > C_{t-2} \land O_{t-1} \le O_{t-2} \land L_{t-1} < L_{t-2} \land \mathrm{W}_t \land \mathrm{Short}(t) \land O_t > L_{t-1}$$
- **Source / Reference.** Morris (2006); TA-Lib `CDLUNIQUE3RIVER` (`ta_CDLUNIQUE3RIVER.c`).

### `CDLUPSIDEGAP2CROWS` — Upside Gap Two Crows
- **Warm-up:** 12 | **Output:** `-100`
- **Formula:**
  $$\mathrm{W}_{t-2} \land \mathrm{Long}(t-2) \land \mathrm{B}_{t-1}^{\mathrm{c}} \land \mathrm{Short}(t-1) \land \mathrm{gap}^+_{\mathrm{body}}(t-1, t-2) \land \mathrm{B}_t^{\mathrm{c}} \land O_t > O_{t-1} \land C_t < C_{t-1} \land C_t > C_{t-2}$$
- **Source / Reference.** Nison (2001); TA-Lib `CDLUPSIDEGAP2CROWS` (`ta_CDLUPSIDEGAP2CROWS.c`).

### `CDLXSIDEGAP3METHODS` — Upside/Downside Gap Three Methods
- **Warm-up:** 2 | **Output:** `+100` (upside), `-100` (downside)
- **Formula:**
  First two bars share color with a real-body gap between them; third bar has
  opposite color, opens inside bar $t-1$'s body, and closes inside bar $t-2$'s
  body (filling the gap).
- **Source / Reference.** Nison (2001); TA-Lib `CDLXSIDEGAP3METHODS` (`ta_CDLXSIDEGAP3METHODS.c`).

---

## Multi-Bar Patterns (4–5 Bars & Stateful)

### `CDL3LINESTRIKE` — Three-Line Strike
- **Warm-up:** 8 | **Output:** `+100` (bullish), `-100` (bearish)
- **Formula:**
  Three consecutive bars of the same color making progressively higher closes
  (bullish) or lower closes (bearish), each opening within the prior body
  (with `NEAR`), followed by a 4th bar of opposite color that opens beyond
  $C_{t-1}$ and closes beyond $O_{t-3}$.
- **Source / Reference.** Nison (2001); TA-Lib `CDL3LINESTRIKE` (`ta_CDL3LINESTRIKE.c`).

### `CDLBREAKAWAY` — Breakaway
- **Warm-up:** 14 | **Output:** `+100` (bullish), `-100` (bearish)
- **Formula:**
  5-bar pattern: bar $t-4$ is `Long`; bar $t-3$ shares color and gaps away in
  body; bars $t-2, t-1$ continue the drift; bar $t$ reverses color, is `Long`,
  and closes inside the gap between $t-4$ and $t-3$.
- **Source / Reference.** Morris (2006); TA-Lib `CDLBREAKAWAY` (`ta_CDLBREAKAWAY.c`).

### `CDLCONCEALBABYSWALL` — Concealing Baby Swallow
- **Warm-up:** 13 | **Output:** `+100`
- **Formula:**
  4 black bars: $t-3, t-2$ are black marubozus; $t-1$ gaps down at open and
  trades up into $t-2$'s body; $t$ opens above $H_{t-1}$ and closes below
  $L_{t-1}$ (engulfing $t-1$).
- **Source / Reference.** Morris (2006); TA-Lib `CDLCONCEALBABYSWALL` (`ta_CDLCONCEALBABYSWALL.c`).

### `CDLHIKKAKE` — Hikkake Pattern
- **Warm-up:** 5 | **Output:** `±100` (initial), `±200` (confirmation within 3 bars)
- **Formula:**
  An inside bar ($H_{t-1} < H_{t-2} \land L_{t-1} > L_{t-2}$) followed by a
  bar $t$ breaking strictly outside bar $t-1$ on one side while failing to
  break the other side (`+100` if lower high and lower low; `-100` if higher
  high and higher low). Confirmed (`±200`) if a close within the next 3 bars
  breaks the inside bar's opposite extreme.
- **Source / Reference.** Dan Chesler (2004); TA-Lib `CDLHIKKAKE` (`ta_CDLHIKKAKE.c`).

### `CDLHIKKAKEMOD` — Modified Hikkake Pattern
- **Warm-up:** 10 | **Output:** `±100` (initial), `±200` (confirmation within 3 bars)
- **Formula:**
  Same trap/confirmation logic as `CDLHIKKAKE`, with the added requirement that
  the inside bar's close lies `NEAR` its low (for bullish) or `NEAR` its high
  (for bearish).
- **Source / Reference.** Dan Chesler (2004); TA-Lib `CDLHIKKAKEMOD` (`ta_CDLHIKKAKEMOD.c`).

### `CDLLADDERBOTTOM` — Ladder Bottom
- **Warm-up:** 14 | **Output:** `+100`
- **Formula:**
  5-bar pattern: three black bars ($t-4, t-3, t-2$) with falling opens and
  closes; bar $t-1$ is black with a non-very-short upper shadow; bar $t$ is
  white, opens above $O_{t-1}$, and closes above $H_{t-1}$.
- **Source / Reference.** Morris (2006); TA-Lib `CDLLADDERBOTTOM` (`ta_CDLLADDERBOTTOM.c`).

### `CDLMATHOLD` — Mat Hold
- **Warm-up:** 14 | **Output:** `+100` | **Penetration:** $\pi = 0.5$
- **Formula:**
  5-bar bullish continuation: bar $t-4$ is `Long` white; bars $t-3, t-2, t-1$
  are `Short` (bar $t-3$ black gapping up in body above $t-4$); pullback bars
  remain above $C_{t-4} - \pi B_{t-4}$ (and above $O_{t-4}$); bar $t$ is white
  and closes above the highs of bars $t-3, t-2, t-1$.
- **Source / Reference.** Nison (2001); TA-Lib `CDLMATHOLD` (`ta_CDLMATHOLD.c`).

### `CDLRISEFALL3METHODS` — Rising/Falling Three Methods
- **Warm-up:** 14 | **Output:** `+100` (rising), `-100` (falling)
- **Formula:**
  5-bar continuation: bar $t-4$ is `Long`; bars $t-3, t-2, t-1$ are `Short`
  opposite-color (or neutral) drift candles staying within bar $t-4$'s
  high-low range; bar $t$ is `Long` matching bar $t-4$'s color and closing
  beyond $C_{t-4}$.
- **Source / Reference.** Nison (2001); TA-Lib `CDLRISEFALL3METHODS` (`ta_CDLRISEFALL3METHODS.c`).
