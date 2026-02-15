"""
Synthetic national land valuation model.
"""

TOTAL_US_LAND_SQMI = 3_531_905
TOTAL_CITIZENS = 333_000_000

AVG_LAND_VALUE_PER_SQMI = 3_500_000

DENSITY_RINGS = {
    "urban_core": 3.0,
    "urban": 2.0,
    "suburban": 1.3,
    "town": 0.9,
    "rural": 0.5,
}