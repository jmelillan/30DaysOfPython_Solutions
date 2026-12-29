#Day 12 - Exercises

import random
import string

# Exercises - Lvl 1
# 1 - Write a function which generates a six digit/character random_user_id
def random_user_id(length: int=6) -> str:
    characters = string.ascii_letters + string.digits
    user_id = "".join(random.choices(characters, k=length))
    return user_id
print(random_user_id())

# 2 - Modify the previous task. Declare a function named user_id_gen_by_user. 
# It doesn’t take any parameters but it takes two inputs using input(). 
# One of the inputs is the number of characters and the second input is the number of IDs which are supposed to be generated
def user_id_gen_by_user():
    num_char = int(input("Number of characters: "))
    num_ids = int(input("Number of IDs: "))
    characters = string.ascii_letters + string.digits
    user_ids = []
    for _ in range(num_ids):
        user_ids.append("".join(random.choices(characters, k=num_char)))
    return "\n".join(user_ids)
print(user_id_gen_by_user())

# 3 - Write a function named rgb_color_gen. It will generate rgb colors (3 values ranging from 0 to 255 each)
def rgb_color_gen():
    return f"rgb({random.randint(0,255)},{random.randint(0,255)},{random.randint(0,255)})"
print(rgb_color_gen())


# Exercises - Lvl 2
# 1 - Write a function list_of_hexa_colors which returns any number of hexadecimal colors in an array 
# (six hexadecimal numbers written after #. Hexadecimal numeral system is made out of 16 symbols, 
# 0-9 and first 6 letters of the alphabet, a-f. Check the task 6 for output examples)
def list_of_hexa_colors(num_colors):
    lst_hexa_colors = []
    hexa_chars = string.hexdigits[:16]
    for i in range(num_colors):
        lst_hexa_colors.append("#" + "".join(random.choices(hexa_chars, k=6)))
    return lst_hexa_colors
print(list_of_hexa_colors(3))

# 2 - Write a function list_of_rgb_colors which returns any number of RGB colors in an array
def list_of_rgb_colors(num_rgb):
    lst_rgb_colors = []
    for i in range(num_rgb):
        lst_rgb_colors.append(f"rgb({random.randint(0,255)},{random.randint(0,255)},{random.randint(0,255)})")
    return lst_rgb_colors
print(list_of_rgb_colors(3))

# 3 - Write a function generate_colors which can generate any number of hexa or rgb colors
def generate_colors(hexa_rgb, num):
    if hexa_rgb == 'hexa':
        return list_of_hexa_colors(num)
    elif hexa_rgb == 'rgb':
        return list_of_rgb_colors(num)
print(generate_colors('hexa', 3))
print(generate_colors('hexa', 1))
print(generate_colors('rgb', 3))
print(generate_colors('rgb', 1))


# Exercises - Lvl 3
# 1 - Call your function shuffle_list, it takes a list as a parameter and it returns a shuffled list
def shuffle_list(lst):
    random.shuffle(lst)
    return lst
print(shuffle_list([1,2,3,4]))

# 2 - Write a function which returns an array of seven random numbers in a range of 0-9. All the numbers must be unique
def random_array7():
    arr = set()
    while len(arr) < 7:
        arr.add(random.randint(0,9))
    return arr
print(random_array7())