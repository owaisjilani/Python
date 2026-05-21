import math


def paint_cal(height, width, cover):
    num_of_cans = math.ceil((height * width) / cover)
    print(f"You will need {num_of_cans} cans of paint")


height = int(input("Enter your height : "))
width = int(input("Enter your width in m: "))
coverage = 5


#paint_cal(height = height , width = width , cover = coverage)

#prime number
def prime_number(num):
    #num = int(input("Enter a number: "))
    prime = False
    for n in range(2, num):
        if num % n == 0:
            prime = True
    if prime:
        print(f"{num} not a prime number")
    else:
        print(f"{num}  a prime number")


# for num in range(2, 10):
#     prime_number(num)
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's']
text = str(input("Enter a text: "))
shift = int(input("Enter a shift: "))


def encrypt(text, shift):
    encrypted_text = ""
    for letter in text:
        position = alphabet.index(letter)
        new_position = position + shift
        encrypted_text += alphabet[new_position]

    print(f"The encrypted text is {encrypted_text}")


def decrypt(text, shift):
    decrypt_text = ""
    for letter in text:
        position = alphabet.index(letter)
        new_position = position - shift
        decrypt_text += alphabet[new_position]

    print(f"The decrypted text is {decrypt_text}")


encrypt(text, shift)
