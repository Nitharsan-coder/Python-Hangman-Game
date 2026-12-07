import random
from hangman_stages import logo
from hangman_words import word_list
from hangman_stages import stages
print(logo[0])
lives=6
word=random.choice(word_list)
place="_ "*len(word)
print(place)
disp1=[]
disp2=[]
game_over=False
while not game_over:
  disp=""
  guess=str(input("Enter a letter:"))
  guess=guess.lower()
  if guess in disp1 or guess in disp2:
    print("Letter already Guessed!Enter another letter")

  else:
    for i in word:
      if(i==guess):
        disp+=guess
        disp1.append(guess)
      elif(i in disp1):
        disp+=i
      else:
        disp+="_ "
    if guess not in disp:
      lives-=1
      disp2.append(guess)
      print("The letter is not present in the word!Try again")
    else:
      print("The letter is present in the word!Congratulations")
    print(disp)
    print(stages[lives])
    print("Life reamining:",lives)
    if(lives==0):
      game_over=True
      print("Sorry!The game is over")
      print("The word was:",word)
    if "_" not in disp:
        game_over=True
        print("Congratulation,You guessed the word correctly")