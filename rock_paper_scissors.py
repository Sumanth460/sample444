"""
WORKFLOW OF PROJECT:
1. Take input from user (Rock, Paper, Scissor)
2. Computer chooses randomly
3. Compare and print result

Cases:
A- Rock
Rock - Rock = tie
Rock - Paper = Paper Win
Rock - Scissor = Rock Win

B- Paper
Paper - Paper = tie
Paper - Rock = Paper Win
Paper - Scissor = Scissor Win

C- Scissor
Scissor - Scissor = tie
Scissor - Rock = Rock Win
Scissor - Paper = Scissor Win

"""

import random
item_list = ["rock","paper","scissor"]

user_score = 0
comp_score = 0
round_no = 1

print("🎮 Best of 3 - Rock Paper Scissors")

while user_score < 2 and comp_score < 2:

    print(f"--- Round {round_no} ---")
    
    user_choice = input("Enter your move (rock, paper, scissor): ").lower()

    if user_choice == "quit":
        print("Game ended.")
        print(f"Final Score -> You: {user_score}, Computer: {comp_score}")
        break

    if user_choice not in item_list:
        print("Invalid input ❌")    
        continue
    
    comp_choice = random.choice(item_list)

    print(f"User choice = {user_choice}")
    print(f"Computer choice = {comp_choice}")
    
    # Cases
    if user_choice == comp_choice:
        print("Result: Tie")

    elif user_choice == "rock":
        if comp_choice == "paper":
            print("Result: Paper covers Rock, Computer win")
            comp_score += 1
        else:
            print("Result: Rock smashes Scissor, You win")
            user_score += 1

    elif user_choice == "paper":
        if comp_choice == "rock":
            print("Result: Paper covers Rock, You win")
            user_score += 1                
        else:
            print("Result: Scissor cuts Paper, Computer win")
            comp_score += 1 

    elif user_choice == "scissor":
        if comp_choice == "rock":
            print("Result: Rock smashes Scissor, Computer win")
            comp_score += 1
        else:
            print("Result: Scissor cuts Paper, You win")               
            user_score += 1
    
    
    print(f"Score -> You: {user_score} | Computer: {comp_score}") 
    round_no += 1

print("Match Over!")

if user_score > comp_score:
    print("You won the match!")
else:
    print("Computer won the match!")
    