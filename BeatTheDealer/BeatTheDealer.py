#BeatTheDealer

"""This program begins by giving the player $100. Ask the player 
how much money they would like to wager. The wager must be at least 
$1 and cannot eceed the player's current balance. If the wager is
invalid, ask again."""


import random

def roll_dice(label="You"):
    die1 = random.randrange(1, 7)
    die2 = random.randrange(1, 7)
    print(f"{label} rolled: {die1} and {die2}")
    return die1 + die2

def player_turn():
    print("\nYour turn!")
    total = roll_dice("You")
    print(f"Your total: {total}")
    
    roll_count = 1
    while total < 21:
        choice = input("Roll again or stay? (R/S): ").upper()
        if choice == 'R':
            total += roll_dice("You")
            roll_count += 1
            if roll_count > 1:
                print(f"You total: {total}")
            else:
                print(f"Your total: {total}")
            if total > 21:
                break
        elif choice == 'S':
            break
    return total

def dealer_turn():
    print("\nDealer’s turn!")
    total = 0
    roll_count = 0
    while total < 17:
        total += roll_dice("Dealer")
        roll_count += 1
        if roll_count == 1:
            print(f"Dealer total: {total}")
        else:
            print(f"Dealer’s total: {total}")
    return total

def main():
    print("WELCOME TO BEAT THE DEALER!")
    balance = 100
    print(f"Starting balance: ${balance}\n")
    
    while balance > 0:
        wager = int(input("Enter your wager: "))
        while wager < 1 or wager > balance:
            print(f"Wager must be between $1 and ${balance}. Try again.")
            wager = int(input("Enter your wager: "))
        
        player_total = player_turn()
        
        if player_total > 21:
            print(f"\nBUST! You lose ${wager}.")
            balance -= wager
        else:
            dealer_total = dealer_turn()
            print()
            
            if dealer_total > 21:
                print(f"Dealer busts! You win ${wager}.")
                balance += wager
            elif player_total > dealer_total:
                print(f"You win ${wager}!")
                balance += wager
            elif dealer_total > player_total:
                print(f"Dealer wins! You lose ${wager}.")
                balance -= wager
            else:
                print("It’s a tie!")
        
        print(f"Your balance: ${balance}")
        
        if balance <= 0:
            break
            
        play_again = input("\nPlay another round? (Y/N): ").upper()
        if play_again != 'Y':
            break
        print()
        
    print("\nGAME OVER!")
    print(f"Final balance: ${balance}")
    print("Thanks for playing!")

main()