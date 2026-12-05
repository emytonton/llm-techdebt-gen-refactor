class EncryptionUtils:
    """
    This is a class that provides methods for encryption, including the Caesar cipher, 
    Vigenere cipher, and Rail Fence cipher.
    """

    def __init__(self, key):
        """
        Initializes the class with a key.
        :param key: The key to use for encryption, str.
        """
        self.key = key

    def _shift_char(self, char, shift):
        """
        Helper method to shift a single character by a given amount.
        :param char: The character to shift, str.
        :param shift: The number of positions to shift, int.
        :return: The shifted character, str.
        """
        if not char.isalpha():
            return char
        
        start = ord('a') if char.islower() else ord('A')
        return chr((ord(char) - start + shift) % 26 + start)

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
        return "".join(self._shift_char(char, shift) for char in plaintext)

    def vigenere_cipher(self, plaintext):
        """
        Encrypts the plaintext using the Vigenere cipher.
        :param plaintext: The plaintext to encrypt, str.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.vigenere_cipher("abc")
        'kfa'
        """
        ciphertext = []
        key_index = 0
        key_len = len(self.key)
        
        for char in plaintext:
            if char.isalpha():
                # Calculate shift based on the current key character
                key_char = self.key[key_index % key_len].lower()
                shift = ord(key_char) - ord('a')
                
                ciphertext.append(self._shift_char(char, shift))
                key_index += 1
            else:
                ciphertext.append(char)
                
        return "".join(ciphertext)

    def rail_fence_cipher(self, plain_text, rails):
        """
        Encrypts the plaintext using the Rail Fence cipher.
        :param plain_text: The plaintext to encrypt, str.
        :param rails: The number of rails to use for encryption, int.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.rail_fence_cipher("abc", 2)
        'acb'
        """
        if rails <= 1:
            return plain_text

        fence = [[] for _ in range(rails)]
        rail = 0
        direction = 1  # 1 for moving down, -1 for moving up

        for char in plain_text:
            fence[rail].append(char)
            rail += direction
            
            # Reverse direction at the boundaries
            if rail == 0 or rail == rails - 1:
                direction *= -1

        return "".join("".join(rail_list) for rail_list in fence)
