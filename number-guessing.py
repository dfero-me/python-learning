#Generate a random number and store it to variable
#get the input from the user on guessing the number
#validate the guessing the number - if the guessed number and stored is same - won, else - you lose, the correct number is (Generated number)
# V.2, give three chances to user, it should be in loop for 3 chances, if user won within any three chances, progam will complete, after 3 chances user will get output as you lose the correct number is 

import random
number = random.randint(1, 10)
chance = 1
print("You have 3 chances to guess the correct number")
while chance <= 3:
#   print(chance)
  chance += 1
  guess = int(input("Guess the number from [1 to 10] "))
  if guess == number:
    print("Congratulations!, You WON")
    chance = 1
    break
  else:
    difference = abs(number - guess)
    if difference <= 1:
        print("Your guess is very close")
    elif difference <= 2:
        print("Your guess is close")
    elif difference >= 3:
        print("Your guess is Far")
 
if chance == 4:
    print("Game Over, The Correct number is ", number)