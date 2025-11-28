# nth_prime.py

from typing import Callable

PrimeDetector = Callable[[int], bool]

def nth_prime_via_detector(n: int, detector: PrimeDetector) -> int:
    """
    Given a prime detector `detector(k)` that returns True iff k is prime,
    compute the n-th prime p_n.

    This is the algorithmic counterpart of the formula

        p_n = 1 + sum_{m=2}^{B(n)} I_n(m)

    where I_n(m) is 1 if the number of primes <= m is < n, else 0.
    """
    if n < 1:
        raise ValueError("n must be >= 1")

    count = 0
    m = 1

    while True:
        m += 1
        if detector(m):
            count += 1
            if count == n:
                return m

if __name__ == "__main__":
    from prime_detectors import is_prime_trial, is_prime_wilson

    for detector, name in [(is_prime_trial, "trial division"),
                           (is_prime_wilson, "Wilson")]:
        print(f"Using detector: {name}")
        for n in range(1, 30):
            print(f"p_{n} =", nth_prime_via_detector(n, detector))
        print()
