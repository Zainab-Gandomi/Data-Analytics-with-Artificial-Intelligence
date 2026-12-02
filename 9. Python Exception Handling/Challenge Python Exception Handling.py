
def convert_to_human_years(age, animal):
    conversion_factors = {
        "dog": 7,
        "cat": 6
    }
    factor = conversion_factors[animal]
    human_age = age * factor
    return human_age


# Write your code here
try:
    pet_type = input("Is your pet a dog or a cat?").lower()
    pet_age = float(input(f"Enter your {pet_type}'s age in years:"))
    converted_age = round(convert_to_human_years(pet_age, pet_type), 2 )
    print(f"Your {pet_type} is approximately {converted_age } human years old.")

except KeyError:
    print("Error:Please enter the correct pet name!")
except ValueError:
    print("Error: The age is not valid!!")
except Exception as e:
    print(f"Error is {e}")