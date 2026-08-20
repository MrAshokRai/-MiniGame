import random as rn

number = rn.randint(1,100)
guess = 0

try:
    while guess != number:
        while True:
            try:
                guess = int(input("Enter Guess (1-100):"))
                break
            except ValueError:
                print("Please enter a valid integer.")

        if (guess < number):
            print("Guess Higher!")
        elif (guess > number):
            print("Guess Lower!")
        else:
            print("You won!")
except KeyboardInterrupt:
    print("\nGame Interrupted... Exiting..")