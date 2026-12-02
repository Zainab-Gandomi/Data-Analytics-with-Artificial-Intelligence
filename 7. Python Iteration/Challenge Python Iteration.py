
correct_numbers = [42, 18, 77]
game_records = []

# Write your code here
for number in correct_numbers:
    guess_count = 0
    print("Guess the number between 1 and 100.")
    
    while True:
        input_number = input ("Enter your guess:")
        guess_number = int(input_number)
        guess_count += 1
        
    
        if guess_number < number:
            print("Too low! Try again.")
        elif guess_number > number:
            print("Too high! Try again.")
        else:    
            print(f"Correct! The number was {number}.")
            break
            
    game_records.append(guess_count)
    
print("Game summary:")    
for i, guesses in enumerate(game_records):
    print(f"Round {i + 1}: {guesses} guesses")