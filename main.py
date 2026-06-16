import time
import random
def main():
    print("Welcome to the guessing game!")
    time.sleep(1)
    print("I am thinking of a number between 1 and 100.")
    time.sleep(1)
    number = random.randint(1, 100)
    attempts = 0
    while True:
        guess = input("Enter your guess: ")
        attempts += 1
        try:
            guess = int(guess)
            if guess < number:
                print("Too low! Try again.")
            elif guess > number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You've guessed the number {number} in {attempts} attempts!")
                break
        except ValueError:
            print("Invalid input. Please enter a number.")
if __name__ == "__main__":    main()

