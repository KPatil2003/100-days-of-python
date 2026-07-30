import random
HARD_LEVEL_TURNS = 5
EASY_LEVEL_TURNS = 10

def difficulty():
    level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if level == "easy":
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS

def check_answer(user_guess,actual_answer,turns):
    if user_guess > actual_answer:
        print("Too high.")
        return turns - 1
    elif user_guess < actual_answer:
        print("Too low.")
        return turns - 1
    else:
        print(f"You got it! The answer was {actual_answer}.")
        return turns
    
def game():
    turns = 0
    print("welcome to number guessing game")
    print("i'm thinking of number btw 1 to 100.")
    answer = random.randint(1, 100)
    turns = difficulty()

    guess = 0
    while guess != answer:
        print(f"you have remaining {turns} attempts to guess the number.")
        guess = int(input("Make a guess: "))
        turns = check_answer(guess, answer, turns)
        
        if turns == 0:
            print(f"You've run out of guesses, the answer was {answer}.")
            return
        elif guess != answer:
            print("Guess again.")

game()