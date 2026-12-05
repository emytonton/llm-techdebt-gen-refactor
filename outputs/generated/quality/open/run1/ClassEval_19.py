import math

class ChandrasekharSieve:
    """
    This is a class that uses the Chandrasekhar's Sieve method to find all prime numbers within the range
    """

    def __init__(self, n):
        """
        Initialize the ChandrasekharSieve class with the given limit.
        :param n: int, the upper limit for generating prime numbers
        """
        self.n = n
        self.primes = self.generate_primes()

    def generate_primes(self):
        """
        Generate prime numbers up to the specified limit using the Chandrasekhar sieve algorithm.
        :return: list, a list of prime numbers
        >>> cs = ChandrasekharSieve(20)
        >>> cs.generate_primes()
        [2, 3, 5, 7, 11, 13, 17, 19]
        """
        if self.n < 2:
            return []

        # Initialize a boolean array "is_prime[0..n]" and set all 
        # entries it to true. A value in is_prime[i] will 
        # finally be false if i is Not a prime, else true.
        is_prime = [True] * (self.n + 1)
        is_prime[0] = is_prime[1] = False

        # We only need to iterate up to the square root of n
        limit = int(math.isqrt(self.n))
        for p in range(2, limit + 1):
            if is_prime[p]:
                # Update all multiples of p starting from p*p
                for i in range(p * p, self.n + 1, p):
                    is_prime[i] = False

        # Collect all indices that remained True
        return [p for p, prime in enumerate(is_prime) if prime]

    def get_primes(self):
        """
        Get the list of generated prime numbers.
        :return: list, a list of prime numbers
        >>> cs = ChandrasekharSieve(20)
        >>> cs.get_primes()
        [2, 3, 5, 7, 11, 13, 17, 19]
        """
        return self.primes
