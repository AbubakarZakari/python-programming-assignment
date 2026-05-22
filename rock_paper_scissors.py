# rock_paper_scissors.py - Client 20
import random

def start_game():
    print("💎💎💎💎💎")
    print("Welcome to the Rock, Paper, Scissors Game!")
    print("💎💎💎💎💎")
    
    options_list = ["rock", "paper", "scissors"]
    
    while True:
        # Accept student friendly keyboard inputs
        selected_move = input("Choose rock, paper, or scissors (or enter 'stop' to close): ").strip().lower()
        
        if selected_move == 'stop':
            print("Game terminated. Thank you for playing!")
            break
            
        if selected_move not in options_list:
            print("Selection error. Please check your spelling and try again.\n")
            continue
            
        # Let the computer make a choice
        computer_pick = random.choice(options_list)
        print("Your Selection: " + selected_move)
        print("Computer Selection: " + computer_pick)
        
        # Simple logical checks to determine game outcomes
        if selected_move == computer_pick:
            print("Result: This round is a draw match!")
        elif (selected_move == "rock" and computer_pick == "scissors") or \
             (selected_move == "scissors" and computer_pick == "paper") or \
             (selected_move == "paper" and computer_pick == "rock"):
            print("Result: Excellent! You beat the computer!")
        else:
            print("Result: The computer wins this round.")
        print("💎💎💎💎💎\n")

if __name__ == '__main__':
    start_game()
