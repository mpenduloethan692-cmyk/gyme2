guess = input("Enter your Guess(1-10)")

def guessLogic():
    import random
    randomNum = random.randint(1,10)
    print(randomNum)
        
randomNum = guessLogic()

if guess == randomNum:
    print("you guessed correctly")

