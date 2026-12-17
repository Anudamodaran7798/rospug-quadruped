"""Offline RosPug example. Use a reference pose to align a second pose."""

from csv import DictReader
from math import isfinite, radians, sqrt
from pathlib import Path
from statistics import mean

# This example uses a fixed, illustrative order inside each joint group.
LEGS = ("FL", "FR", "RL", "RR")
POLICY_ORDER = tuple(
    leg + "_" + joint for joint in ("hip", "thigh", "shin") for leg in LEGS
)


def read_poses(path):
    poses = {}
    with path.open(newline="", encoding="utf-8") as source:
        for row in DictReader(source):
            joint = row["joint"]
            if joint in poses or joint not in POLICY_ORDER:
                raise ValueError(f"Repeated or unknown joint {joint}")
            values = tuple(float(row[key]) for key in (
                "sign", "zero_reading_deg", "reference_deg",
                "test_reading_deg", "expected_deg"
            ))
            if not all(map(isfinite, values)) or values[0] not in (-1, 1):
                raise ValueError(f"Check sign and angles for {joint}")
            poses[joint] = values
    missing = set(POLICY_ORDER) - poses.keys()
    if missing:
        raise ValueError(f"Missing joints {sorted(missing)}")
    return poses


def analyze(poses):
    """Return simulated observations in policy order, regardless of CSV row order."""
    for joint in POLICY_ORDER:
        sign, zero_reading, reference, reading, expected = poses[joint]
        raw = sign * reading
        offset = reference - sign * zero_reading
        mapped = raw + offset
        yield joint, offset, radians(mapped), raw - expected, mapped - expected


def rms(values):
    return sqrt(mean(x * x for x in values))


if __name__ == "__main__":
    file = Path(__file__).with_name("example_poses.csv")
    results = list(analyze(read_poses(file)))
    print("Illustrative data only. All calculations run offline.")
    print("Policy order    Offset (deg)   Mapped (rad)   Test error (deg)")
    for joint, offset, angle, _, error in results:
        print(f"{joint:<14} {offset:>10.2f} {angle:>14.4f} {error:>15.2f}")
    print(f"Raw RMS error        {rms(r[3] for r in results):.3f} deg")
    print(f"Corrected RMS error  {rms(r[4] for r in results):.3f} deg")
