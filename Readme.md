# Programming Assignment 1 – Prime Detector to Prime Computer

This repo contains my solution to PA-1.

- `prime_detectors.py`  
  Implements two prime detectors:
  - `is_prime_trial(n)`: trial-division-based primality test (O(√n))
  - `is_prime_wilson(n)`: primality test using Wilson's theorem (slower, for demo)

- `nth_prime.py`  
  Implements `nth_prime_via_detector(n, detector)`, which uses any
  prime detector to compute the n-th prime by counting primes from 2 upwards.

Run:

```bash
python nth_prime.py
