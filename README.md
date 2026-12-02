
# LQPA Simulation

This project simulates a **Land Quota Per American (LQPA)** system in which:

- All US land is equally owned by citizens
- Each citizen receives a tax-free land value entitlement (LQPA)
- Property value above that entitlement is progressively taxed
- Property value below it becomes a refundable tax rebate (UBI-like)

see [notebook](notebook) for additional details

## Key Concepts

- **LQPA Area** = Total US land / total citizens
- **LQPA Value** = LQPA area × average land value
- **Tax Base** = Property value − LQPA value

## Features

- Synthetic population-density land valuation
- Smooth hybrid progressive tax curve
- Adjustable policy knobs
- Outputs a comparative LQPA table (0.25 → 30 LQPA)

## Run

```bash
python lqpa_simulation.py
```

## Tune Policy

Edit the `TaxCurveKnobs` section in `lqpa_simulation.py` to explore outcomes.

## License

MIT (recommended)
