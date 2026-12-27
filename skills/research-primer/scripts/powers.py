import argparse
from fractions import Fraction
import json


def powers(n: int, a: Fraction, epsilon: Fraction) -> dict:
    if type(n) is not int or not 1 <= n <= 10000:
        raise ValueError("n must be an integer in [1,10000]")
    if not isinstance(a, Fraction) or not isinstance(epsilon, Fraction):
        raise TypeError("enter exact rational a and epsilon")
    if not (0 < a < 1 and 0 < epsilon < 1):
        raise ValueError("a and epsilon must both be strictly between 0 and 1")
    # 指数过大时只报告已验证的范围，不能把有限搜索写成不存在。
    if a**10000 >= epsilon:
        raise ValueError("no strict threshold within the 10000-power search budget")
    lo, hi = 0, 10000
    while hi - lo > 1:
        middle = (lo + hi) // 2
        if a**middle < epsilon:
            hi = middle
        else:
            lo = middle
    # Bernoulli 不等式为随 n 变化的点提供统一下界。
    witness = 1 - (1 - epsilon) / (2 * n)
    lower = 1 - n * (1 - witness)
    if not (0 < witness < 1 and lower > epsilon and witness**n >= lower):
        raise ArithmeticError("invalid moving witness")
    return {
        "n": n,
        "a": str(a),
        "epsilon": str(epsilon),
        "first_strict_N_on_closed_subinterval": hi,
        "strict_bound_at_n": a**n < epsilon,
        "moving_x": str(witness),
        "error_lower_bound_at_moving_x": str(lower),
        "closed_unit_limit_at_one": 1,
        "sup_error_on_open_right_interval": 1,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Exact checks for x^n on [0,a], [0,1) and [0,1].")
    parser.add_argument("--n", required=True, type=int)
    parser.add_argument("--a", required=True, type=Fraction)
    parser.add_argument("--epsilon", required=True, type=Fraction)
    args = parser.parse_args()
    print(json.dumps(powers(args.n, args.a, args.epsilon), indent=2))
