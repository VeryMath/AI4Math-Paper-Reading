import argparse
from fractions import Fraction
import json


def endpoint_checks(segments) -> dict:
    time = displacement = energy = Fraction(0)
    for duration, velocity in segments:
        if not isinstance(duration, Fraction) or not isinstance(velocity, Fraction):
            raise TypeError("enter exact rational durations and signed velocity differences")
        if duration <= 0:
            raise ValueError("each segment must have positive duration")
        time += duration
        displacement += duration * velocity
        energy += duration * velocity**2
    if not time:
        raise ValueError("provide at least one segment")
    # 对非负量比较平方，保留有理数精度，避免计算根号。
    rms_squared = energy / time
    bound_squared = time * energy
    if displacement**2 > bound_squared or time**2 * rms_squared != bound_squared:
        raise ArithmeticError("Cauchy bound or normalization failed")
    return {
        "T": str(time),
        "distance": str(abs(displacement)),
        "integral_L2_squared": str(energy),
        "RMS_squared": str(rms_squared),
        "corrected_bound_squared": str(bound_squared),
        "attains_bound": displacement**2 == bound_squared,
        "violates_unit_factor_integral": displacement**2 > energy,
        "violates_unit_factor_RMS": displacement**2 > rms_squared,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare bounds for paths starting together.")
    parser.add_argument("--segment", type=Fraction, nargs=2, action="append", required=True,
                        metavar=("DURATION", "VELOCITY_DIFFERENCE"))
    print(json.dumps(endpoint_checks(parser.parse_args().segment), indent=2))
