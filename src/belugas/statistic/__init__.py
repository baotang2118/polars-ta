"""Statistical measures, which summarise a window of values rather than price action."""

from belugas.statistic.correlation import beta, correl
from belugas.statistic.dispersion import stddev, var, zscore
from belugas.statistic.regression import (
    linearreg,
    linearreg_angle,
    linearreg_intercept,
    linearreg_slope,
    tsf,
)

__all__ = [
    "beta",
    "correl",
    "linearreg",
    "linearreg_angle",
    "linearreg_intercept",
    "linearreg_slope",
    "stddev",
    "tsf",
    "var",
    "zscore",
]
