import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game = [rock, paper, scissors]
print("Welcome to Rock Paper Scissors!\n"
      "Type 0 for Rock, 1 for Paper, 2 for Scissors.\n")

player = int(input("You choose : "))
if player <0 or player > 2 :
    print("Invalid choice!")
else :
    if player == 0 :
        print("Rock")
    elif player == 1 :
        print("Paper")
    else :
        print("Scissors")

    computer = random.randint(0,2)
    print("Computer choose : ",computer)
    if computer == 0:
        print("Rock")
    elif computer == 1:
        print("Paper")
    elif computer == 2:
        print("Scissors")
    print(game[computer])

    if player == computer :
        print("Draw")
    elif player == 0 and computer == 1 :
        print("You lose!")
    elif player == 0 and computer == 2 :
        print("You win!")
    elif player == 1 and computer == 0 :
        print("You win!")
    elif player == 1 and computer == 2 :
        print("You lose!")
    elif player == 2 and computer == 0 :
        print("You lose!")
    elif player == 2 and computer == 1 :
        print("You win!")
    else :
        print("Invalid choice!")



