# Write your corrected implementation for Task 3 here.
# Do not modify `task3.py`.

import math

def average_valid_measurements(values):
    total = 0.0
    valid = 0

    for v in values:
        # FIX: ignore missing values
        if v is None:
            continue

        # FIX: skip values that cannot be converted to a number
        try:
            num = float(v)
        except (TypeError, ValueError):
            continue

        # FIX: ignore NaN and infinity to keep average meaningful
        if not math.isfinite(num):
            continue

        total += num
        valid += 1

    # FIX: avoid division by zero when there are no valid measurements
    if valid == 0:
        return 0.0

    # FIX: divide by number of valid measurements, not total input length
    return total / valid
