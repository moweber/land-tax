"""
Progressive tax curves for LQPA excess land use.
"""

import math
from dataclasses import dataclass


@dataclass
class TaxCurveKnobs:
    base_rate: float = 0.0
    mid_rate: float = 0.015
    high_rate: float = 0.05
    mid_start: float = 1.0
    curve_steepness: float = 0.35


def tax_rate_from_lqpa(lqpa_owned: float, knobs: TaxCurveKnobs) -> float:
    """
    Hybrid smooth progressive curve.
    """

    if lqpa_owned <= knobs.mid_start:
        return 0.0

    excess = lqpa_owned - knobs.mid_start
    rate = knobs.high_rate * (1 - math.exp(-knobs.curve_steepness * excess))

    return min(rate, knobs.high_rate)