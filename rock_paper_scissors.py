import random


rps = ["rock", "paper", "scissors"]

print("Rock, Paper, or Scissors?")

user_choice = input().lower()


if user_choice not in rps:
    print("Please type Rock, Paper, or Scissors.")

comp_choice = random.choice(rps)
print("You picked: " + user_choice)
print ("Computer picked: " + comp_choice)

if user_choice == comp_choice:
    print("It's a tie!")
elif user_choice == rps[0] and comp_choice == rps[2]:
    print("You win!")
elif user_choice == rps[2] and comp_choice == rps[0]:
    print ("Computer wins!")
elif user_choice == rps[2] and comp_choice == rps[1]:
    print("You win!")
elif user_choice == rps[1] and comp_choice == rps[2]:
    print ("Computer wins!")
elif user_choice == rps[1] and comp_choice == rps[0]:
    print("You win!")
elif user_choice == rps[0] and comp_choice == rps[1]:
    print ("Computer wins!")