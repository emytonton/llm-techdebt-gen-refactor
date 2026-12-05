```python
from typing import List, Iterator


class DecryptionUtils:
    """
    Provides methods for decryption using Caesar cipher, Vigenere cipher, and Rail Fence cipher.
    """

    _ALPHABET_SIZE = 26
    _LOWER_A = ord('a')
    _LOWER_Z = ord('z')
    _UPPER_A = ord('A')
    _UPPER_Z = ord('Z')

    def __init__(self, key: str) -> None:
        """
        Initializes the decryption utility with a key.

        :param key: The key to use for decryption (used by Vigenere cipher).
        """
        self.key = key

    # --------------------------------------------------------------------- #
    # Public API
    # --------------------------------------------------------------------- #
    def caesar_decipher(self, ciphertext: str, shift: int) -> str:
        """
        Deciphers the given ciphertext using the Caesar cipher.

        :param ciphertext: The ciphertext to decipher.
        :param shift: The shift to use for decryption.
        :return: The deciphered plaintext.
        >>> d = DecryptionUtils('key')
        >>> d.caesar_decipher('ifmmp', 1)
        'hello'
        """
        shift = shift % self._ALPHABET_SIZE
        return ''.join(self._shift_char(c, -shift) for c in ciphertext)

    def vigenere_decipher(self, ciphertext: str) -> str:
        """
        Deciphers the given ciphertext using the Vigenere cipher.

        :param ciphertext: The ciphertext to decipher.
        :return: The deciphered plaintext.
        >>> d = DecryptionUtils('key')
        >>> d.vigenere_decipher('ifmmp')
        'ybocl'
        """
        if not self.key:
            return ciphertext

        key_shifts = self._prepare_key_shifts()
        if not key_shifts:
            return ciphertext

        result = []
        key_iter = self._cycle_key_shifts(key_shifts)

        for char in ciphertext:
            if char.isalpha():
                shift = next(key_iter)
                result.append(self._shift_char(char, -shift))
            else:
                result.append(char)

        return ''.join(result)

    def rail_fence_decipher(self, encrypted_text: str, rails: int) -> str:
        """
        Deciphers the given ciphertext using the Rail Fence cipher.

        :param encrypted_text: The ciphertext to decipher.
        :param rails: The number of rails to use for decryption.
        :return: The deciphered plaintext.
        >>> d = DecryptionUtils('key')
        >>> d.rail_fence_decipher('Hoo!el,Wrdl l', 3)
        'Hello, World!'
        """
        n = len(encrypted_text)
        if rails <= 1 or rails >= n:
            return encrypted_text

        # Calculate rail lengths by simulating the zigzag path
        rail_lengths = self._calculate_rail_lengths(n, rails)

        # Split ciphertext into rails according to calculated lengths
        rails_chars = self._split_into_rails(encrypted_text, rail_lengths)

        # Reconstruct plaintext by traversing the zigzag pattern
        return self._reconstruct_from_rails(rails_chars, n, rails)

    # --------------------------------------------------------------------- #
    # Private helpers
    # --------------------------------------------------------------------- #
    @classmethod
    def _shift_char(cls, char: str, shift: int) -> str:
        """Shift a single alphabetic character by *shift* positions (negative for left)."""
        if 'a' <= char <= 'z':
            base = cls._LOWER_A
        elif 'A' <= char <= 'Z':
            base = cls._UPPER_A
        else:
            return char

        offset = (ord(char) - base + shift) % cls._ALPHABET_SIZE
        return chr(base + offset)

    def _prepare_key_shifts(self) -> List[int]:
        """Convert the key string into a list of shifts (0-25). Non-alphabetic chars are ignored."""
        shifts = []
        for k in self.key:
            if 'a' <= k <= 'z':
                shifts.append(ord(k) - self._LOWER_A)
            elif 'A' <= k <= 'Z':
                shifts.append(ord(k) - self._UPPER_A)
        return shifts

    @staticmethod
    def _cycle_key_shifts(shifts: List[int]) -> Iterator[int]:
        """Yield key shifts cyclically."""
        idx = 0
        while True:
            yield shifts[idx % len(shifts)]
            idx += 1

    @staticmethod
    def _calculate_rail_lengths(text_len: int, rails: int) -> List[int]:
        """Simulate the zigzag path to determine how many characters fall on each rail."""
        rail_lengths = [0] * rails
        row = 0
        direction = 1  # 1 = down, -1 = up

        for _ in range(text_len):
            rail_lengths[row] += 1
            row += direction
            if row == 0 or row == rails - 1:
                direction *= -1

        return rail_lengths

    @staticmethod
    def _split_into_rails(text: str, rail_lengths: List[int]) -> List[List[str]]:
        """Split ciphertext into a list of rails (each rail is a list of chars)."""
        rails_chars = []
        start = 0
        for length in rail_lengths:
            rails_chars.append(list(text[start:start + length]))
            start += length
        return rails_chars

    @staticmethod
    def _reconstruct_from_rails(rails_chars: List[List[str]], text_len: int, rails: int) -> str:
        """Traverse the zigzag pattern, popping chars from rails to rebuild plaintext."""
        result = []
        row = 0
        direction = 1

        for _ in range(text_len):
            result.append(rails_chars[row].pop(0))
            row += direction
            if row == 0 or row == rails - 1:
                direction *= -1

        return ''.join(result)
```