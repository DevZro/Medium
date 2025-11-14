import string
from copy import deepcopy

class Cipher:
    def __init__(self):
        pass

    def encipher(self, message):
        raise NotImplementedError

    def decipher(self, cipher):
        raise NotImplementedError
    
class EnigmaMachine(Cipher):

    Rotors = ["EKMFLGDQVZNTOWYHXUSPAIBRCJ", "AJDKSIRUXBLHWTMCQGZNPYFVOE", 
    "BDFHJLCPRTXVZNYEIWGAKMUSQO", "ESOVPZJAYQUIRHXLNFTGKDCMWB",
    "VZBRGITYUPSDNHLXAWMJQOFECK"]

    Reflector = "YRUHQSLDPXNGOKMIEBFZCWVJAT"

    def __init__(self, key): 
        # key is a list of 4 lists for rotor indices, rotor positions, notch positions and plugboard
        super().__init__()
        self.alpha = string.ascii_uppercase

        # list of 3 distinct numbers between 0 and 4 (inclusive) representing rotor used and order
        self.rotor_indices = key[0] 

        # list of 3 numbers between 0 and 25 (inclusive) representing position of each rotor
        self.rotor_positions = key[1]

        # list of 3 numbers between 0 and 25 (inclusive) representing position of each notch
        # the third number doesn't affect operations but should still be added
        self.notch_positions = key[2]

        # list of 26 numbers representing what each number is connected to on the plugboard
        # each number must agree pairwise i.e. if the 3rd number is 12 then the 12th number must be 3
        # positions with no plugs should be left as 0
        try: # if the 4th list is empty, there will be no error
            self.plugboard = key[3]
        except IndexError:
            self.plugboard = [0 for i in range(26)] 

    def rotor_passthrough(self, letter, rotor_index, rotor_position):
        alpha_letter_position = (self.alpha.index(letter) + rotor_position) % 26
        relative_letter_position = self.alpha.index(EnigmaMachine.Rotors[rotor_index][alpha_letter_position])
        absolute_letter_position = (relative_letter_position - rotor_position) % 26
        return self.alpha[absolute_letter_position]
        
    def inverse_rotor_passthrough(self, letter, rotor_index, rotor_position):
        alpha_letter_position = (self.alpha.index(letter) + rotor_position) % 26
        relative_letter_position = EnigmaMachine.Rotors[rotor_index].index(self.alpha[alpha_letter_position])
        absolute_letter_position = (relative_letter_position - rotor_position) % 26
        return self.alpha[absolute_letter_position]

    def reflector_passthrough(self, letter):
        return EnigmaMachine.Reflector[self.alpha.index(letter)]

    def total_passthrough(self, letter):
        if self.plugboard[self.alpha.index(letter)] != 0:
            letter = self.alpha[self.plugboard[self.alpha.index(letter)] - 1]
        
        for index, position in zip(self.rotor_indices, self.rotor_positions):
            letter = self.rotor_passthrough(letter, index, position)
            
        letter = self.reflector_passthrough(letter)

        for index, position in zip(reversed(self.rotor_indices), reversed(self.rotor_positions)):
            letter = self.inverse_rotor_passthrough(letter, index, position)

        if self.plugboard[self.alpha.index(letter)] != 0:
            letter = self.alpha[self.plugboard[self.alpha.index(letter)] - 1]

        return letter

    def clean(self, message):
        message = message.upper()
        new_message = "" 
        for c in message:
            if c in self.alpha:
                new_message += c
        return new_message

    def advance_rotors(self):
        for i in range(len(self.rotor_positions)):
            self.rotor_positions[i] += 1
            if self.rotor_positions != self.notch_positions[i]:
                break

    def encipher(self, message):
        message = self.clean(message)
        code = ""
        for c in message:
            self.advance_rotors()
            code += self.total_passthrough(c)
        return code

    def decipher(self, message):
        return self.encipher(message)
    

# Enigma in Action    
plugboard = [0 for i in range(26)]

# F to O
plugboard[5] = 15
plugboard[14] = 6

# B to L
plugboard[1] = 12
plugboard[11] = 2

# A to E
plugboard[0] = 5
plugboard[4] = 1

# R to Q
plugboard[17] = 17
plugboard[16] = 18

# J to W
plugboard[9] = 23
plugboard[22] = 10

# Above there is shenanigans with zero indexing

encoder = EnigmaMachine([[2, 1, 3], [10, 12, 14], [9, 7, 5], plugboard])
decoder = deepcopy(encoder)

cipher = encoder.encipher("I propose to consider the question, can machines think?")
message = decoder.decipher(cipher)

print(cipher)
print(message)