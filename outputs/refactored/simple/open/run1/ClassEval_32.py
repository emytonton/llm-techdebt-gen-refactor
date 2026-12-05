class DecryptionUtils:
    """
    This is a class that provides methods for decryption, including the Caesar cipher, 
    Vigenere cipher, and Rail Fence cipher.
    """

    def __init__(self, key):
        """
        Initializes the decryption utility with a key.
        :param key: The key to use for decryption, str.
        """
        self.key = key

    def _shift_char(self, char, shift):
        """
        Helper method to shift a single character backward for decryption.
        :param char: The character to shift.
        :param shift: The amount to shift backward.
        :return: The shifted character.
        """
        if not char.isalpha():
            return char
        
        start = ord('a') if char.islower() else ord('A')
        # Shift backward for decryption and wrap around the alphabet
        return chr((ord(char) - start - shift) % 26 + start)

    def caesar_decipher(self, ciphertext, shift):
        """
        Deciphers the given ciphertext using the Caesar cipher
        :param ciphertext: The ciphertext to decipher, str.
        :param shift: The shift to use for decryption, int.
        :return: The deciphered plaintext, str.
        >>> d = DecryptionUtils('key')
        >>> d.caesar_decipher('ifmmp', 1)
        'hello'
        """
        return "".join(self._shift_char(char, shift) for char in ciphertext)

    def vigenere_decipher(self, ciphertext):
        """
        Deciphers the given ciphertext using the Vigenere cipher
        :param ciphertext: The ciphertext to decipher, str.
        :return: The deciphered plaintext, str.
        >>> d = DecryptionUtils('key')
        >>> d.vigenere_decipher('ifmmp')
        'ybocl'
        """
        plaintext = []
        key = self.key.lower()
        key_len = len(key)
        key_index = 0

        for char in ciphertext:
            if char.isalpha():
                # Calculate shift based on the current key character
                shift = ord(key[key_index % key_len]) - ord('a')
                plaintext.append(self._shift_char(char, shift))
                key_index += 1
            else:
                plaintext.append(char)
        
        return "".join(plaintext)

    def rail_fence_decipher(self, encrypted_text, rails):
        """
        Deciphers the given ciphertext using the Rail Fence cipher
        :param encrypted_text: The ciphertext to decipher, str.
        :param rails: The number of rails to use for decryption, int.
        :return: The deciphered plaintext, str.
        >>> d = DecryptionUtils('key')
        >>> d.rail_fence_decipher('Hoo!el,Wrdl l', 3)
        'Hello, World!'
        """
        if rails <= 1 or rails >= len(encrypted_text):
            return encrypted_text

        # Determine the rail index for each character in the original sequence
        rail_indices = []
        rail = 0
        direction = 1
        for _ in range(len(encrypted_text)):
            rail_indices.append(rail)
            rail += direction
            if rail == 0 or rail == rails - 1:
                direction *= -1

        # Map the encrypted characters back to their original positions
        plaintext = [None] * len(encrypted_text)
        current_char_idx = 0
        for r in range(rails):
            for i, rail_val in enumerate(rail_indices):
                if rail_val == r:
                    plaintext[i] = encrypted_text[current_char_idx]
                    current_char_idx += 1
        
        return "".join(plaintext)
