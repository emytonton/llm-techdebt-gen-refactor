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
        ciphertext = ""
        for char in plaintext:
            if char.isalpha():
                # Determine if the character is uppercase or lowercase to set the ASCII offset
                start = ord('a') if char.islower() else ord('A')
                # Shift the character and wrap around the alphabet using modulo 26
                ciphertext += chr((ord(char) - start + shift) % 26 + start)
            else:
                # Non-alphabetic characters are added as they are
                ciphertext += char
        return ciphertext

    def vigenere_cipher(self, plaintext):
        """
        Encrypts the plaintext using the Vigenere cipher.
        :param plaintext: The plaintext to encrypt, str.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.vigenere_cipher("abc")
        'kfa'

        """
        ciphertext = ""
        key_index = 0
        key_len = len(self.key)
        
        for char in plaintext:
            if char.isalpha():
                # Determine the offset for the plaintext character
                start = ord('a') if char.islower() else ord('A')
                
                # Determine the shift value from the current key character
                # The key is treated as case-insensitive for the shift value
                key_char = self.key[key_index % key_len].lower()
                shift = ord(key_char) - ord('a')
                
                # Apply the shift and wrap around
                ciphertext += chr((ord(char) - start + shift) % 26 + start)
                key_index += 1
            else:
                # Non-alphabetic characters are added as they are and do not advance the key index
                ciphertext += char
                
        return ciphertext

    def rail_fence_cipher(self, plain_text, rails):
        """
        Encrypts the plaintext using the Rail Fence cipher.
        :param plaintext: The plaintext to encrypt, str.
        :param rails: The number of rails to use for encryption, int.
        :return: The ciphertext, str.
        >>> e = EncryptionUtils("key")
        >>> e.rail_fence_cipher("abc", 2)
        'acb'

        """
        if rails == 1:
            return plain_text

        # Create a list of lists to represent the rails
        fence = [[] for _ in range(rails)]
        rail = 0
        direction = 1  # 1 for moving down, -1 for moving up

        for char in plain_text:
            fence[rail].append(char)
            rail += direction
            
            # Change direction when we hit the top or bottom rail
            if rail == rails - 1 or rail == 0:
                direction *= -1

        # Flatten the rails into a single string
        ciphertext = "".join(["".join(rail_list) for rail_list in fence])
        return ciphertext
