# willans.py

import math

def willans_detector(j: int) -> int:
    """
    Willans' prime detector F(j) based on Wilson's theorem.

    Returns 1 if j is prime or j == 1, else 0.
    """
    if j < 1:
        return 0
    # Direct translation: floor(cos^2(pi * ((j-1)! + 1) / j))
    val = math.cos(math.pi * (math.factorial(j - 1) + 1) / j)
    # numerical safety margin
    return int((val * val) + 1e-12)


def willans_nth_prime(n: int) -> int:
    """
    Direct implementation of Willans' formula for the n-th prime.

    WARNING: astronomically slow; only usable for very small n
    (e.g., n <= 5 or 6).
    """
    if n < 1:
        raise ValueError("n must be >= 1")

    total = 0
    upper = 2 ** n  # safe bound, as in the original construction

    for m in range(1, upper + 1):
        # S(m) = 1 + sum_{j=1}^m F(j)
        S = 1 + sum(willans_detector(j) for j in range(1, m + 1))
        inner = n / S
        term = int(inner ** (1.0 / n))  # floor
        total += term

    return 1 + total
