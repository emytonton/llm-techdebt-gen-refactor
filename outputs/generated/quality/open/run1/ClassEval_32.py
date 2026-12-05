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
        plaintext = []
        for char in ciphertext:
            if char.isalpha():
                # Determine if the character is uppercase or lowercase to set the ASCII offset
                start = ord('A') if char.isupper() else ord('a')
                # Shift backward and wrap around the alphabet using modulo 26
                deciphered_char = chr((ord(char) - start - shift) % 26 + start)
                plaintext.append(deciphered_char)
            else:
                # Non-alphabetic characters are added as is
                plaintext.append(char)
        return "".join(plaintext)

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
        key_index = 0
        key_length = len(key)

        for char in ciphertext:
            if char.isalpha():
                start = ord('A') if char.isupper() else ord('a')
                # Calculate the shift based on the current character of the key
                shift = ord(key[key_index % key_length]) - ord('a')
                # Decipher the character and wrap around the alphabet
                deciphered_char = chr((ord(char) - start - shift) % 26 + start)
                plaintext.append(deciphered_char)
                # Only increment key index for alphabetic characters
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
        if rails <= 1:
            return encrypted_text

        # Create a matrix to mark the zigzag pattern
        fence = [['\n' for _ in range(len(encrypted_text))] for _ in range(rails)]
        
        # Mark the positions in the fence that will be filled with characters
        rail = 0
        direction = 1
        for i in range(len(encrypted_text)):
            fence[rail][i] = '*'
            rail += direction
            if rail == 0 or rail == rails - 1:
                direction *= -1

        # Fill the marked positions with the characters from the encrypted text
        index = 0
        for r in range(rails):
            for c in range(len(encrypted_text)):
                if fence[r][c] == '*' and index < len(encrypted_text):
                    fence[r][c] = encrypted_text[index]
                    index += 1

        # Read the fence in the zigzag order to reconstruct the plaintext
        result = []
        rail = 0
        direction = 1
        for i in range(len(encrypted_text)):
            result.append(fence[rail][i])
            rail += direction
            if rail == 0 or rail == rails - 1:
                direction *= -1

        return "".join(result)
