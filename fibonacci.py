#!/usr/bin/env python3
"""
Prime number sequence calculator
"""


def is_prime(n):
    """
    Check if a number is prime.

    Args:
        n: Number to check

    Returns:
        True if n is prime, False otherwise
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def primes(n):
    """
    Generate the first n prime numbers.

    Args:
        n: Number of prime numbers to generate

    Returns:
        List of prime numbers
    """
    if n <= 0:
        return []

    prime_list = []
    candidate = 2
    while len(prime_list) < n:
        if is_prime(candidate):
            prime_list.append(candidate)
        candidate += 1

    return prime_list


def prime_generator(n):
    """
    Generator function to yield prime numbers.

    Args:
        n: Number of prime numbers to yield
    """
    count = 0
    candidate = 2
    while count < n:
        if is_prime(candidate):
            yield candidate
            count += 1
        candidate += 1


def nth_prime(n):
    """
    Calculate the nth prime number (1-indexed).

    Args:
        n: Index of the prime number to calculate (1-indexed)

    Returns:
        The nth prime number
    """
    if n < 1:
        raise ValueError("n must be positive")

    count = 0
    candidate = 2
    while count < n:
        if is_prime(candidate):
            count += 1
            if count == n:
                return candidate
        candidate += 1


if __name__ == "__main__":
    n = 10

    print(f"First {n} prime numbers:")
    print(primes(n))

    print(f"\nUsing generator:")
    print(list(prime_generator(n)))

    print(f"\nThe 10th prime number (1-indexed): {nth_prime(10)}")
