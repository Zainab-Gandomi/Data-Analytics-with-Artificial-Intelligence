
# Quiz questions stored as a list of dictionaries
quiz_questions = [
    {
        "question": "What is the output of: len(['ant', 'dog', 'cat'])?",
        "choices": {"a": "IndexError", "b": "3", "c": "cat"},
        "correct": "b"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "choices": {"a": "func", "b": "define", "c": "def"},
        "correct": "c"
    },
    {
        "question": "What does the string method .upper() do?",
        "choices": {
            "a": "Converts a string to lowercase", 
            "b": "Reverses a string", 
            "c": "Converts a string to uppercase"
        },
        "correct": "c"
    }
]

# write your code here

# write your code here

# Set the user's score to 0
score = 0
question_index = 0 

# Loop through each question
for question in quiz_questions:
    question_index += 1

    print(f"\nQuestion {question_index}: {question['question']}")

    # Showing the answer for each question
    for choice, answer in question["choices"].items():
        print(f"{choice}: {answer}")

    # Asking user to get answer for each question 
    while True:
        user_answer = input(" Please answer the question (a, b, c):").strip().lower()

        if user_answer in question["choices"]:
            break
        else:
            print("please Enter the valid answer(a,b,or c.)")

    # Compare with the correct answer
    if user_answer == question["correct"]:
        print("Correct!!  Well done.")

        score += 1

    else:
        print("Your answer is not correct!!") 


# Display final result
num_question = len(quiz_questions)
percentage = (score/ num_question) * 100

print("--- Quiz Complete ---")
print(f"You got {score} out of {num_question} correct.")

# Display the feadback for score
if score == num_question:
    print("Excellent! You got a perfect score!")
elif percentage > 50:
    print("Well done! You passed the quiz.")
else:
    print("Keep practising, you'll get better with time!")



