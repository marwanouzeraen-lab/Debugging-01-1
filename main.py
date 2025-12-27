import string

def encrypt_word(word, shift):
    
    alphabet = string.ascii_lowercase * 2
    upper_case_alphabet = string.ascii_uppercase * 2
    encrypted_word = ""

    for letter in word:
   
        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = position + shift
            encrypted_word += alphabet[new_position]

        elif letter in upper_case_alphabet:
            position = upper_case_alphabet.index(letter)
            new_position = position + shift
            encrypted_word += upper_case_alphabet[new_position]

        else:
            encrypted_word += letter

    print(f"The encrypted message is: {encrypted_word}")

user_word = input("Enter the message: ")
user_shift = int(input("Enter a shift number: "))

encrypt_word(word=user_word, shift=user_shift)


