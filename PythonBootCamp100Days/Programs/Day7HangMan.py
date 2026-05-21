import random

word_list = ['ardvark', 'baboon', 'camel']
choosen_word = random.choice(word_list)
lives = len(choosen_word)
print(f"Choosen word: {choosen_word}")
choosen_len = len(choosen_word)
new_list= []
for let in range(choosen_len):
    new_list.append("_")
print(new_list)

def guessLetter():
    guess = input("Guess a letter: ").lower()
    count = 0
    for letter in choosen_word:
        if letter == guess:
            new_list[count] = guess
        count += 1
    print(new_list)
#while  "_" in new_list:
while lives > 0:
    guessLetter()
    lives -= 1
    if lives == 0:
        print("You lost")

print(new_list)