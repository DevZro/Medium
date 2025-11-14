import random
import string

class Cipher:
    def __init__(self):
        pass

    def encipher(self, message):
        raise NotImplementedError

    def decipher(self, cipher):
        raise NotImplementedError

class ShiftCipher(Cipher):
    def __init__(self, key):
        # key is the shift
        super().__init__()
        self.key = key
        self.alpha = string.ascii_lowercase

    def encipher(self, message):
        message = message.lower()
        code = ""
        for c in message:
            if c not in self.alpha:
                code += c
                continue
            code += self.alpha[(self.alpha.index(c) + self.key) % 26]
        return code

    def decipher(self, code):
        code = code.lower()
        message = ""
        for c in code:
            if c not in self.alpha:
                message += c
                continue
            message += self.alpha[(self.alpha.index(c) - self.key) % 26]
        return message

class SubstitutionCipher(Cipher):
    def __init__(self, key):
        # key is a random seed to generate the scramble
        super().__init__()
        self.key = key
        self.alpha = string.ascii_lowercase
        
        scramble = [c for c in self.alpha]
        random.seed = key
        random.shuffle(scramble)
        self.scramble = "".join(scramble)

    def encipher(self, message):
        message = message.lower()
        code = ""
        for c in message:
            if c not in self.alpha:
                code += c
                continue
            code += self.scramble[self.alpha.index(c)]
        return code

    def decipher(self, code):
        code = code.lower()
        message = ""
        for c in code:
            if c not in self.alpha:
                message += c
                continue
            message += self.alpha[self.scramble.index(c)]
        return message
    
class VigenereCipher(Cipher):
    def __init__(self, key):
        # key is a list of all the various shifts
        super().__init__()
        self.key = key
        self.length = len(key)
        self.alpha = string.ascii_lowercase
        
    def encipher(self, message):
        message = message.lower()
        code = ""
        i = 0
        for c in message:
            if c not in self.alpha:
                code += c
                continue
            code += self.alpha[(self.alpha.index(c) + self.key[i]) % 26]
            i = (i + 1) % self.length
        return code

    def decipher(self, code):
        code = code.lower()
        message = ""
        i = 0
        for c in code:
            if c not in self.alpha:
                message += c
                continue
            message += self.alpha[(self.alpha.index(c) - self.key[i]) % 26]
            i = (i + 1) % self.length
        return message
    
class PermutationCipher(Cipher):
    def __init__(self, key): 
        # key is of the form (a, b) a is length, b is random seed
        super().__init__()
        self.key = key
        self.encoder = list(range(0, key[0]))
        random.Random(key[1]).shuffle(self.encoder)

        self.decoder = [self.encoder.index(i) for i in range(key[0])]
        
        self.alpha = string.ascii_lowercase

    def permutater(self, block, encode=True):
        code = ""
        encoder = self.encoder if encode else self.decoder
        for i in encoder:
            code += block[i]
        return code
        
    def clean(self, message):
        message = message.lower()
        new_message = "" 
        for c in message:
            if c in self.alpha:
                new_message += c
        return new_message
            
    def encipher(self, message):
        message = self.clean(message)
        code = ""
        for i in range((-1 * (len(message) % self.key[0])) % self.key[0]):
            message += random.choice(self.alpha)
        for i in range(0, len(message), self.key[0]):
            code += self.permutater(message[i : i + self.key[0]], True)
        return code

    def decipher(self, code):
        code = self.clean(code)
        message = ""
        for i in range(0, len(code), self.key[0]):
            message += self.permutater(code[i : i + self.key[0]], False)
        return message
    
# Shift Cipher
caesar_cipher = ShiftCipher(3)
code = caesar_cipher.encipher("I come to bury Caesar, not to praise him")
message = caesar_cipher.decipher(code)

print(code, message, sep="\n")

# Substitution Cipher
sub_cipher = SubstitutionCipher(42)
code = sub_cipher.encipher("I think therefore I am")
message = sub_cipher.decipher(code)

print(code, message, sep="\n")

# Vigenere Cipher
vigenere_cipher = VigenereCipher([3, 1, 4, 15, 9, 2])
code = vigenere_cipher.encipher("God does not play dice with the universe")
message = vigenere_cipher.decipher(code)

print(code, message, sep="\n")

# Permutation Cipher
permute_cipher = PermutationCipher((6, 42))
code = permute_cipher.encipher("I propose to consider the question, can machines think?")
message = permute_cipher.decipher(code)

print(code, message, sep="\n")