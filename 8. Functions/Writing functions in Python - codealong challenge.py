
numbers = [12, 45, 60, 87, 999, 200, 84, 42, 87, 77, 2, 3, 77, 99, 20, 55, 1, 64]


def odd_number ( list_number):
    odd_number_list =[]
    for number in list_number:
        if number % 2 != 0:
            odd_number_list.append(number)
        
    return odd_number_list   



        
new_list = print(odd_number(numbers))