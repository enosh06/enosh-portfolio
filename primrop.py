def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def first_n_primes(n):
    """Generate first n prime numbers using filter()."""
    num = 2
    count = 0
    while count < n:
        # filter gives an iterator, but only for the single number
        for p in filter(is_prime, [num]):
            yield p
            count += 1
        num += 1

# Example usage
for p in first_n_primes(10):
    print(p, end=" ")
