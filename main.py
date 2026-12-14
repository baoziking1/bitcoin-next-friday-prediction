#!/usr/bin/env python3
"""Bitcoin Next Friday prediction for make.fun.

Prediction: BTC closes at $47,900 on Friday 2026-12-18.
Reason: Fear & Greed at 7 and a 25.9% drop in a month suggest
selling exhaustion, with price consolidating around $47,500 support.

Method (2026-12-14):
- BTC was ~$47,500-$47,800 on 2026-12-14, down ~2.9% in 24h.
- 1-month return -25.9%, YTD -46.5%, Fear & Greed Index 7 (extreme fear).
- Recent closes: Dec 11 $46,962, Dec 12 $47,625, Dec 13 $47,601.
- Support around $47,500, first resistance $49,347.
- Forecast is a sideways consolidation, +~0.6% from $47,600,
  not a breakout or a breakdown.
"""

PREDICTION_USD = 47900
REASON = (
    "Fear & Greed at 7 and a 25.9% drop in a month suggest "
    "selling exhaustion, with price consolidating around $47,500 support."
)


def main():
    print(f"${PREDICTION_USD:,}")
    print(REASON)


if __name__ == "__main__":
    main()
