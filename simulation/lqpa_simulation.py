"""
LQPA (Land Quota Per American) Simulation Engine
-----------------------------------------------
Pandas-forward simulation for policy experimentation.
"""

import pandas as pd

from valuation import (
    TOTAL_US_LAND_SQMI,
    TOTAL_CITIZENS,
    AVG_LAND_VALUE_PER_SQMI,
)
from tax_curves import tax_rate_from_lqpa, TaxCurveKnobs


def compute_lqpa_area():
    return TOTAL_US_LAND_SQMI / TOTAL_CITIZENS


def compute_lqpa_value():
    return compute_lqpa_area() * AVG_LAND_VALUE_PER_SQMI


def run_lqpa_table(
    max_lqpa: float = 30.0,
    step: float = 0.25,
    knobs: TaxCurveKnobs = TaxCurveKnobs(),
) -> pd.DataFrame:
    """
    Generate a DataFrame of LQPA ownership scenarios.
    """

    lqpa_value = compute_lqpa_value()

    owned_lqpa = pd.Series(
        [round(x, 2) for x in frange(step, max_lqpa, step)],
        name="owned_lqpa",
    )

    df = pd.DataFrame({"owned_lqpa": owned_lqpa})
    df["property_value"] = df["owned_lqpa"] * lqpa_value
    df["lqpa_entitlement_value"] = lqpa_value
    df["delta_vs_lqpa"] = df["property_value"] - lqpa_value

    df["tax_rate"] = df["owned_lqpa"].apply(
        lambda x: tax_rate_from_lqpa(x, knobs)
    )

    df["tax_liability"] = df.apply(
        lambda row: (
            row["delta_vs_lqpa"]
            if row["delta_vs_lqpa"] <= 0
            else row["delta_vs_lqpa"] * row["tax_rate"]
        ),
        axis=1,
    )

    return df


def frange(start, stop, step):
    while start <= stop:
        yield start
        start += step


if __name__ == "__main__":
    df = run_lqpa_table()
    lqpa_value = compute_lqpa_value()

    print(f"\nLQPA Value Per Citizen: ${lqpa_value:,.2f}\n")
    print(
        df[
            [
                "owned_lqpa",
                "property_value",
                "delta_vs_lqpa",
                "tax_rate",
                "tax_liability",
            ]
        ].to_string(index=False, float_format="{:,.2f}".format)
    )