```python
class EncryptionUtils:
    """
    Provides methods for encryption, including the Caesar cipher,
    Vigenere cipher, and Rail Fence cipher.
    """

    def __init__(self, key: str):
        """
        Initializes the class with a key.
        :param key: The key to use for encryption, str.
        """
        self.key = key

    @staticmethod
    def _shift_character(char: str, shift: int) -> str:
        """Shifts an alphabetic character by a given amount while preserving case."""
        if not char.isalpha():
            return char
        
        ascii_offset = ord('A') if char.isupper() else ord('a')
        return chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)

    def caesar_cipher(self, plaintext: str, shift: int) -> str:
        """
        Encrypts the plaintext using the Caesar cipher.
        :param plaintext: The plaintext to encrypt, str.
        :param shift: The number of characters to shift each character in the plaintext, int.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.caesar_cipher("abc", 1)
        'bcd'
        """
        return "".join(self._shift_character(char, shift) for char in plaintext)

    def vigenere_cipher(self, plaintext: str) -> str:
        """
        Encrypts the plaintext using the Vigenere cipher.
        :param plaintext: The plaintext to encrypt, str.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.vigenere_cipher("abc")
        'kfa'
        """
        if not self.key:
            return plaintext

        key_length = len(self.key)
        ciphertext = []
        key_index = 0

        for char in plaintext:
            if char.isalpha():
                key_char = self.key[key_index % key_length]
                key_shift = ord(key_char.lower()) - ord('a')
                ciphertext.append(self._shift_character(char, key_shift))
                key_index += 1
            else:
                ciphertext.append(char)

        return "".join(ciphertext)

    def rail_fence_cipher(self, plain_text: str, rails: int) -> str:
        """
        Encrypts the plaintext using the Rail Fence cipher.
        :param plain_text: The plaintext to encrypt, str.
        :param rails: The number of rails to use, int.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.rail_fence_cipher("abc", 2)
        'acb'
        """
        if rails <= 1 or rails >= len(plain_text):
            return plain_text

        fence = [[] for _ in range(rails)]
        rail, direction = 0, 1

        for char in plain_text:
            fence[rail].append(char)
            if rail == 0:
                direction = 1
            elif rail == rails - 1:
                direction = -1
            rail += direction

        return "".join("".join(rail_chars) for rail_chars in fence)
```