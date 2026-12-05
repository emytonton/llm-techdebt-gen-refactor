```python
class EncryptionUtils:
    """
    This is a class that provides methods for encryption, including the Caesar cipher, Vigenere cipher, and Rail Fence cipher.
    """

    def __init__(self, key):
        """
        Initializes the class with a key.
        :param key: The key to use for encryption, str.
        """
        self.key = key
        # Precompute Vigenere key shifts for efficiency
        self._vigenere_shifts = self._compute_vigenere_shifts(key)

    @staticmethod
    def _compute_vigenere_shifts(key):
        """Compute shift values from key (a=0, b=1, ...). Non-letters are ignored."""
        return [ord(k) - ord('a') for k in key.lower() if 'a' <= k <= 'z']

    @staticmethod
    def _shift_char(char, shift):
        """Shift a single alphabetic character by shift positions, preserving case."""
        if 'a' <= char <= 'z':
            base = ord('a')
            return chr((ord(char) - base + shift) % 26 + base)
        if 'A' <= char <= 'Z':
            base = ord('A')
            return chr((ord(char) - base + shift) % 26 + base)
        return char

    def caesar_cipher(self, plaintext, shift):
        """
        Encrypts the plaintext using the Caesar cipher.
        :param plaintext: The plaintext to encrypt, str.
        :param shift: The number of characters to shift each character in the plaintext, int.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.caesar_cipher("abc", 1)
        'bcd'
        """
        shift = shift % 26
        return ''.join(self._shift_char(char, shift) for char in plaintext)

    def vigenere_cipher(self, plaintext):
        """
        Encrypts the plaintext using the Vigenere cipher.
        :param plaintext: The plaintext to encrypt, str.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.vigenere_cipher("abc")
        'kfa'
        """
        if not self._vigenere_shifts:
            return plaintext

        result = []
        key_index = 0
        for char in plaintext:
            if char.isalpha():
                shift = self._vigenere_shifts[key_index % len(self._vigenere_shifts)]
                result.append(self._shift_char(char, shift))
                key_index += 1
            else:
                result.append(char)
        return ''.join(result)

    def rail_fence_cipher(self, plain_text, rails):
        """
        Encrypts the plaintext using the Rail Fence cipher.
        :param plain_text: The plaintext to encrypt, str.
        :param rails: Number of rails to use, int.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.rail_fence_cipher("abc", 2)
        'acb'
        """
        if rails <= 1 or not plain_text:
            return plain_text

        fence = [[] for _ in range(rails)]
        rail = 0
        direction = 1  # 1 for down, -1 for up

        for char in plain_text:
            fence[rail].append(char)
            rail += direction
            if rail == 0 or rail == rails - 1:
                direction = -direction

        return ''.join(''.join(r) for r in fence)
```