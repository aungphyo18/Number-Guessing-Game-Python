import random 

def start_game():
    random_number = random.randint(1,10)
    max_attempt = 5
    attempt = 0
    
    print("-----Welcome to the number gussing game------")
    print(f"I'm thinking of a number between 1 and 10. You have {max_attempt} tries.")
        
    while attempt < max_attempt :
        try:
             guess_number = int(input(f"\nAttempt {attempt + 1}: Enter your guess (1-10) : "))
        except ValueError:
            print("Enter the Whole Number")
            continue
       
        attempt += 1
        
        if guess_number < random_number:
            print("Too low")
            print(f"Remaining attempts: {max_attempt - attempt}")
        elif guess_number > random_number :
            print("Too high")
            print(f"Remaining attempts: {max_attempt - attempt}")
        else:
            print("You're Correct")
            return
        
    print("\n--- Game Over ---")
    print(f"The correct number was: {random_number}. Better luck next time!")
        
while True: 
  start_game()
  choice = input("Play again or what (y/n) : ").lower().strip()
  if choice != "y":
      print("Thanks for you playing,See you again.")
      break