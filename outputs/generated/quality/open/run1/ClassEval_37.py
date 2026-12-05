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
        for char in plaintext:
            if char.isalpha():
                # Determine if the character is uppercase or lowercase to set the ASCII offset
                start = ord('a') if char.islower() else ord('A')
                # Shift the character and wrap around the alphabet using modulo 26
                shifted_char = chr((ord(char) - start + shift) % 26 + start)
                result.append(shifted_char)
            else:
                # Non-alphabetic characters are added without modification
                result.append(char)
        return "".join(result)

    def vigenere_cipher(self, plaintext):
        """
        Encrypts the plaintext using the Vigenere cipher.
        :param plaintext: The plaintext to encrypt, str.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.vigenere_cipher("abc")
        'kfa'
        """
        result = []
        key = self.key.lower()
        key_index = 0
        
        for char in plaintext:
            if char.isalpha():
                start = ord('a') if char.islower() else ord('A')
                # Calculate the shift based on the current character of the key
                shift = ord(key[key_index % len(key)]) - ord('a')
                # Apply the shift and wrap around the alphabet
                shifted_char = chr((ord(char) - start + shift) % 26 + start)
                result.append(shifted_char)
                # Only increment key index for alphabetic characters
                key_index += 1
            else:
                result.append(char)
        return "".join(result)

    def rail_fence_cipher(self, plain_text, rails):
        """
        Encrypts the plaintext using the Rail Fence cipher.
        :param plaintext: The plaintext to encrypt, str.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.rail_fence_cipher("abc", 2)
        'acb'
        """
        if rails <= 1:
            return plain_text

        # Create a list of lists to represent the rails
        fence = [[] for _ in range(rails)]
        rail = 0
        direction = 1  # 1 for moving down, -1 for moving up

        for char in plain_text:
            fence[rail].append(char)
            rail += direction
            # Reverse direction when reaching the top or bottom rail
            if rail == 0 or rail == rails - 1:
                direction *= -1

        # Flatten the rails into a single string
        return "".join(["".join(rail_chars) for rail_chars in fence])
