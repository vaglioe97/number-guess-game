def main_menu():
    print("=== Number guess (2 players) ===")
    print()
    print("1. Play")
    print("2. How to play")
    print("3. Exit")
    return input("Choose an option: ").strip()

def play_game():
    #validacion de numero secreto que este dentro de 1 y 100.
    while True:
        print("\n" * 30)
        try:      
            secret_number = int(input("Pick a number (1-100)"))           
        except ValueError:
            print("Please enter a number.")
            continue 

        if secret_number<1 or secret_number > 100:        
            print("Number is not valid, try again")
        else:
            break


    
    attempts = 0
    while True:
        try: 
            guess_number = int(input("Guess the number: "))
        except ValueError: 
            print("Please enter a number")
            continue 
        attempts +=1 
        if guess_number < secret_number:
            print("Higher")
        elif guess_number> secret_number:
            print("Lower")
        else: 
            print("-" *10, "Correct!!!", "-" *10)
            print("Total attempts: ", attempts)
            break
    while True:
        play_again = input("Play again? (y/n)").strip().lower()
        if play_again == "y":
            return True
        elif play_again =="n":
            return False
        else:
            print("No valid option")


        

def how_to_play():

    print()
    print("--- HOW TO PLAY ---")
    print()
    print("2 PLAYERS")
    print()
    print("1. Player 1 picks a secret number between 1 and 100")
    print("2. Player 2 tries to guess that number")
    print("3. The game tells you if the number is higher or lower")
    print("3. Attempts are counted")
    input("Press Enter to return to the menu")

def main():
    
    while True:
        choice = main_menu()        
        if choice == "1":
            while play_game():
                pass
        elif choice == "2":
            how_to_play()
        elif choice == "3":
            print("Exiting program")
            break
        else:
            print("Option is not available") 


main()