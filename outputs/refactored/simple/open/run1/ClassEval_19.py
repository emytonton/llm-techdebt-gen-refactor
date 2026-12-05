class ChandrasekharSieve:
    """
    This is a class that uses the Chandrasekhar's Sieve method to find all prime numbers within the range.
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

        # Initialize a boolean array where index represents the number
        is_prime = [True] * (self.n + 1)
        is_prime[0] = is_prime[1] = False

        # Sieve of Eratosthenes implementation
        for p in range(2, int(self.n**0.5) + 1):
            if is_prime[p]:
                # Use slice assignment for optimized marking of non-primes
                is_prime[p*p : self.n + 1 : p] = [False] * len(range(p*p, self.n + 1, p))

        return [p for p in range(2, self.n + 1) if is_prime[p]]

    def get_primes(self):
        """
        Get the list of generated prime numbers.
        :return: list, a list of prime numbers
        >>> cs = ChandrasekharSieve(20)
        >>> cs.get_primes()
        [2, 3, 5, 7, 11, 13, 17, 19]
        """
        return self.primes
