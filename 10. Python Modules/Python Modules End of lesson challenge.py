
# write your code here
# Part 1 Printing the word count

with open("chapter.txt", "r") as file:
    file_read = file.read()
    
split_words = file_read.split()
print(f"The chapter contains {len(split_words)} words.")

# Part 2: Writing a function to generate reading speeds
import random

def generate_reading_speed():
    speeds = []
    for x in range(3):
        speed_rand = random.randrange(150, 300)
        speeds.append(speed_rand)
    return speeds

# Part 3: Writing a function to estimate reading time
import math

def estimate_reading_time(word_count, reading_speed):
    minutes = math.ceil(word_count / reading_speed)
    print(f"At {reading_speed} words per minute, this chapter would take about {minutes} minutes to read.")

# Part 4: Calling the estimate reading time function to print the speeds
words_list = file_read.split()
word_count = len(words_list)    
speeds = generate_reading_speed()

for speed in speeds:
    estimate_reading_time(word_count, speed)    
    