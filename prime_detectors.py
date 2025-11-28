# prime_detectors.py

import math

def is_prime_trial(n: int) -> bool:
    
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    limit = int(math.isqrt(n))
    d = 3
    while d <= limit:
        if n % d == 0:
            return False
        d += 2
    return True


def is_prime_wilson(n: int) -> bool:
    
    if n < 2:
        return False
    return math.factorial(n - 1) % n == n - 1
