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
        result = []
        shift = shift % 26
        for char in plaintext:
            if 'a' <= char <= 'z':
                shifted = ord(char) + shift
                if shifted > ord('z'):
                    shifted -= 26
                result.append(chr(shifted))
            elif 'A' <= char <= 'Z':
                shifted = ord(char) + shift
                if shifted > ord('Z'):
                    shifted -= 26
                result.append(chr(shifted))
            else:
                result.append(char)
        return ''.join(result)

    def vigenere_cipher(self, plaintext):
        """
        Encrypts the plaintext using the Vigenere cipher.
        :param plaintext: The plaintext to encrypt, str.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.vigenere_cipher("abc")
        'kfa'
        """
        key = self.key.lower()
        key_shifts = [ord(k) - ord('a') for k in key if 'a' <= k <= 'z']
        if not key_shifts:
            return plaintext
        
        result = []
        key_index = 0
        for char in plaintext:
            if 'a' <= char <= 'z':
                shift = key_shifts[key_index % len(key_shifts)]
                shifted = ord(char) + shift
                if shifted > ord('z'):
                    shifted -= 26
                result.append(chr(shifted))
                key_index += 1
            elif 'A' <= char <= 'Z':
                shift = key_shifts[key_index % len(key_shifts)]
                shifted = ord(char) + shift
                if shifted > ord('Z'):
                    shifted -= 26
                result.append(chr(shifted))
                key_index += 1
            else:
                result.append(char)
        return ''.join(result)

    def rail_fence_cipher(self, plain_text, rails):
        """
        Encrypts the plaintext using the Rail Fence cipher.
        :param plaintext: The plaintext to encrypt, str.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.rail_fence_cipher("abc", 2)
        'acb'
        """
        if rails <= 1 or not plain_text:
            return plain_text
        
        # Create rails as lists
        fence = [[] for _ in range(rails)]
        rail = 0
        direction = 1  # 1 for down, -1 for up
        
        for char in plain_text:
            fence[rail].append(char)
            rail += direction
            if rail == rails - 1 or rail == 0:
                direction = -direction
        
        # Concatenate rails
        ciphertext = ''.join(''.join(r) for r in fence)
        return ciphertext
```