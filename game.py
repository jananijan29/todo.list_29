import random

rock = """
    _______
---'   ____)
      (_____)r
      (_____)
      (____)
---.__(___)
"""

paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

images = [rock, paper, scissors]

# User input
user_choice = int(input("Type 0 for Rock, 1 for Paper, 2 for Scissors: "))

print("\nYou chose:")
print(images[user_choice])

# Computer choice
computer_choice = random.randint(0, 2)

print("Computer chose:")
print(images[computer_choice])

# Game logic
if user_choice == computer_choice:
    print("Match Draw!")

elif (user_choice == 0 and computer_choice == 2) or \
     (user_choice == 1 and computer_choice == 0) or \
     (user_choice == 2 and computer_choice == 1):
    print("You Win!")

else:
    print("You Lose!")