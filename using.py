import random

name = input("What is your name? ")

print("Good Luck ! ", name)

words = ['rainbow', 'computer', 'science', 'programming',
         'python', 'mathematics', 'player', 'condition',
         'reverse', 'water', 'board', 'geeks']
random1 = random.choice(words)
guessed_words =[]
while True:
    for letter in random1:
        if letter in guessed_words :
            print(letter, end=" ")
        else:
            print("_ ",end = " ")

    guess = input ("\n""guess a word : ")
    guessed_words.append(guess)

    if guess not in random1:
        print("wrong guess " , "\n","try again")
    else:        print("good guess")
    
    if all(letter in guessed_words for letter in random1):
        print("congratulations you have guessed the word correctly", random1)
        break