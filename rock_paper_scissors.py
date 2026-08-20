import random as rn

try:
    user_choice = int(input("Enter your choice:\n0 for Rock\t1 for Paper\t2 for Scissors\n"))
    computer_choice = rn.randint(0,2)
    match computer_choice:
        case 0:
            print("Computer choose: Rock")
        case 1:
            print("Computer choose: Paper")
        case 2:
            print("Computer choose: Scissors")
            
    if computer_choice == user_choice:
        print("Draw!")
    elif computer_choice > user_choice:
        print("You lost!")
    elif user_choice > computer_choice:
        print("You won!")
    elif computer_choice == 0 and user_choice == 2:
        print("You lost!")
    elif user_choice == 0 and computer_choice == 2:
        print("You won!")

except ValueError:
    print("Please enter a valid integer.")
except KeyboardInterrupt:
    print("\nGame Interrupted... Existing..")