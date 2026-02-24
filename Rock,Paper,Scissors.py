import random

def rock_paper_scissors():
    while True:
        user_action = input("Enter your choice:(rock, paper, scissors) ").lower()
        possible_actions = ["rock", "paper", "scissors"]

        if user_action not in possible_actions:
            print("Invalid choice. Please try again between Rock, Paper, Scissors.")
            continue

        computer_action = random.choice(possible_actions)
        print(f"\nYour choice is {user_action}. Computer choice is {computer_action}.\n")

        if  user_action == computer_action:
            print(f"Both players selected {user_action}. It's a draw")
        elif user_action == "rock":
            if computer_action == "scissors":
                print("rock smashes scissors.\n Congratulations You won!")
            else:
                print("Computer chose Paper.\n Paper covers Rock\n Computer wins!")
        elif user_action == "paper":
            if computer_action == "rock":
                print("Paper covers rock.\n Congratulations You won!")
            else:
                print("Computer chose scissors.\n scissors cuts paper\n Computer wins!")
        elif user_action == "scissors":
            if computer_action == "paper":
                print("scissors cuts paper.\n Congratulations You won!")
            else:
                print("Computer chose rock.\n rock smashes scissors\n Computer wins!")

        play_again = input("Do you want to play again? (yes/no) ")
        if play_again.lower() != "yes":
            print("Thank you for playing!\n We hope to see you again!")
            break

if __name__ == "__main__":
    rock_paper_scissors()