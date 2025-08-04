import random

stages = ['''
   +---+
   |   |
   O   |
  /|\  |
   /\   |
       |
--------
--------       
''' , '''
   +---+
   |   |
   O   |
  /|\  |
  /    |
       |
--------
--------       
''' , '''
   +---+
   |   |
   O   |
  /|\  |
       |
       |
--------
--------       
''' , '''
   +---+
   |   |
   O   |
  /\   |
       |
       |
--------
--------       
''' , '''
   +---+
   |   |
   O   |
  /    |
       |
       |
--------
--------       
''' , '''
   +---+
   |   |
   O   |
       |
       |
       |
--------
--------       
''' , '''
   +---+
   |   |
       |
       |
       |
       |
--------
--------       
''']

print("""
 _   _                                         
| | | | __ _ _ __   __ _ _ __ ___   __ _ _ __  
| |_| |/ _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
|  _  | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                   |___/                       
""")
words = ["ardvark", "baboon", "camel", "apple", "ball", "cat", "dog", "egg", "fish", "goat", "hat", "ice", "jam", "kite", "leg", "man", "net", "owl", "pen", "queen", "rat", "sun", "toy", "up", "van", "win", "box", "yes", "zoo", "ant", "bee", "car", "duck", "ear", "frog", "girl", "hand", "ink", "jump", "king", "lamp", "milk", "nest", "orange", "pig", "quick", "rose", "sit", "tree", "umbrella", "vest", "wall", "yarn",]
cword = random.choice(words)
lives = 6
blanks = []
for b in range(len(cword)):
    blanks.append("_")

endgame = False
while not endgame:
    uletter = input("Guess a letter:\n").lower()

    if uletter in blanks:
        print(f"You have already guessed: {uletter}")
    
    for post in range(len(cword)):
        letter = cword[post]
        if letter == uletter:
            blanks[post] = letter
    
    if uletter not in cword:
        lives -= 1
        print(stages[lives])
        print(f"{uletter} is not in the word, you loose a life")
    print(blanks)
    
    if "_" not in blanks:
        endgame = True
        print("\nYou win")
    if lives == 0:
        endgame = True
        print("\nYou loose mf")

