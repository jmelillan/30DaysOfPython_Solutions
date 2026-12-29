# Day 11 - Exercises

# Exercises - Lvl 1
# 1 - Declare a function add_two_numbers. It takes two parameters and it returns a sum
def add_two_numbers(a, b):
    return a + b
print(add_two_numbers(3, 5))

# 2 - Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle
def area_of_circle(r):
    pi = 3.14
    return int(pi * r * r)
print(area_of_circle(10))

# 3 - Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. 
# Check if all the list items are number types. If not do give a reasonable feedback
def add_all_nums(*args):
    total = 0
    for i in args:
        if not isinstance(i, (int,float)) or isinstance(i, bool):
            return "Not all items are numbers."
        else:
            total += i
    return(total)
print(add_all_nums(1, 2, 3))
print(add_all_nums(1, 'cat', 'dog'))

# 4 - Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. 
# Write a function which converts °C to °F, convert_celsius_to-fahrenheit
def celsius_to_fahrenheit(c):
    return f"{c:.2f} °C = {(c * 9/5) + 32:.2f} °F"
print(celsius_to_fahrenheit(5/9))

# 5 - Write a function called check-season, it takes a month parameter 
# and returns the season: Autumn, Winter, Spring or Summer
def check_season(month):
    if month in ['March','April', 'May']:
        return 'Spring'
    elif month in ['June', 'July', 'August']:
        return 'Summer'
    elif month in ['September', 'October', 'November']:
        return 'Autumn'
    elif month in ['December', 'January', 'February']:
        return 'Winter'
    else:
        return 'Invalid month.'
print(check_season('April'))

# 6 - Write a function called calculate_slope which return the slope of a linear equation
def calculate_slope(x1, x2, y1, y2):
    if x1 == x2:
        return f"Division by zero: x1 ({x1}) = x2 ({x2})"
    else:
        return f"Slope: {(y2 - y1)/(x2 - x1)}"
print(calculate_slope(1,2,1,2))

# 7 - Quadratic equation is calculated as follows: ax² + bx + c = 0. 
# Write a function which calculates solution set of a quadratic equation, solve_quadratic_eqn
def solve_quadratic_eqn(a, b, c):
    discriminant = b*b - 4*a*c
    x1 = (-b + (discriminant)**0.5)/(2*a)
    x2 = (-b - (discriminant)**0.5)/(2*a)
    return (x1, x2)
print(solve_quadratic_eqn(1, 4, 4))

# 8 - Declare a function named print_list. 
# It takes a list as a parameter and it prints out each element of the list
def print_list(lst):
    for element in lst:
        print(element, end=" ")
    print()
print_list(['cat', 'dog', 23])

# 9 - Declare a function named reverse_list. 
# It takes an array as a parameter and it returns the reverse of the array (use loops)
def reverse_list(arr1):
    arr2 = []
    for i in range(len(arr1)-1,-1,-1):
        arr2.append(arr1[i])
    return arr2
print(reverse_list(['cat', 'dog', 1]))

def reverse_list2(arr1):
    arr2 = []
    for i in range(len(arr1)):
        arr2.append(arr1.pop())
    return arr2
print(reverse_list(['cat', 'dog', 1]))

# 10 - Declare a function named capitalize_list_items. 
# It takes a list as a parameter and it returns a capitalized list of items
def capitalize_list_items(lst):
    capt_list = []
    for i in lst:
        capt_list.append(i.capitalize())
    return capt_list
print(capitalize_list_items(['cat', 'dog', 'fish']))

# 11 - Declare a function named add_item. It takes a list and an item parameters. 
# It returns a list with the item added at the end
def add_item(lst, new_item):
    lst.append(new_item)
    return lst
print(add_item([1, 2, 3], 4))

# 12 - Declare a function named remove_item. It takes a list and an item parameters. 
# It returns a list with the item removed from it
def remove_item(lst,rem_item):
    lst.remove(rem_item)
    return lst
print(remove_item([1, 2, 3], 2))

# 13 - Declare a function named sum_of_numbers. 
# It takes a number parameter and it adds all the numbers in that range
def sum_of_numbers(number):
    total = 0
    for i in range(number):
        total = total + i + 1
    return total
print(sum_of_numbers(10))

# 14 - Declare a function named sum_of_odds. 
# It takes a number parameter and it adds all the odd numbers in that range
def sum_of_odds(number):
    total = 0
    for i in range(number):
        if (i + 1) % 2 != 0:
           total = total + i + 1
    return total
print(sum_of_odds(5)) 

# 15 - Declare a function named sum_of_even. 
# It takes a number parameter and it adds all the even numbers in that range
def sum_of_even(number):
    total = 0
    for i in range(number):
        if (i + 1) % 2 == 0:
           total = total + i + 1
    return total
print(sum_of_even(8))


# Exercises - Lvl 2:
# 1 - Declare a function named evens_and_odds . 
# It takes a positive integer as parameter and it counts number of evens and odds in the number
def evens_and_odds(n):
    count_evens = 0
    count_odds = 0
    for i in range(1, n + 1, 1):
        if i % 2 == 0:
            count_evens += 1
        elif i % 2 != 0:
            count_odds += 1
    return f"# of evens: {count_evens}\n# of odds: {count_odds}"
print(evens_and_odds(100))

# 2.1 - Call your function factorial, it takes a whole number as a parameter 
# and it return a factorial of the number
def factorial(n):
    fac = 1
    for num in range(2, n + 1):
        fac *= num
    return fac
print(factorial(5))

# 2.2 - Call your function is_empty, it takes a parameter and it checks if it is empty or not
def is_empty(m):
    if len(m) == 0:
        return True
    else:
        return False
print(is_empty([]))
print(is_empty("hello"))
print(is_empty(""))

# 2.3 - Write different functions which take lists. They should calculate_mean, calculate_median, 
# calculate_mode, calculate_range, calculate_variance, calculate_std (standard deviation)
def calculate_mean(lst):
    return sum(lst) / len(lst)
print(calculate_mean([1,2,3,4]))

def calculate_median(lst):
    sorted_lst = sorted(lst)
    if len(sorted_lst) % 2 == 0:
        return (sorted_lst[len(sorted_lst)//2-1] + sorted_lst[len(sorted_lst)//2])/2
    else:
        return sorted_lst[len(sorted_lst)//2]
print(calculate_median([1,2,3,4,5]))
print(calculate_median([1,2,3,4]))

def calculate_mode(lst):
    freq = {}
    for num in lst:
        if num in freq.keys():
            freq[num] = freq[num] + 1
        else:
            freq[num] = 1
    max_count = max(freq.values())
    modes = []
    for k, v in freq.items():
        if v == max_count:
            modes.append(k)
    return modes[0] if len(modes) == 1 else modes
print(calculate_mode([1,2,2,4,5]))

def calculate_range(lst):
    return max(lst) - min(lst)
print(calculate_range([1,2,2,4,5]))

def calculate_variance(lst):
    mean = calculate_mean(lst)
    total = 0
    for i in lst:
        total += (i - mean)**2
    return total / len(lst)
print(calculate_variance([1,2,2,4,5]))

def calculate_std(lst):
    variance = calculate_variance(lst)
    return round(variance**0.5,2)
print(calculate_std([1,2,2,4,5]))

# 2.4 - Write a function called greet which takes a default argument, name. 
# If no argument is supplied it should print "Hello, Guest!", otherwise it should greet the person by name
def greet(name="Guest"):
    print(f"Hello, {name}!")
greet()
greet('Alice')

# 2.5 - Create a function called show_args to take an arbitrary number of named arguments 
# and print their names and values
def show_args(**args):
    for k,v in args.items():
        print(f"name: {k}, value: {v}")
show_args(name="Alice", age=30, city="New York")
# Received: name: Alice, age: 30, city: New York
show_args(name="Bob", pet="Fluffy, the bunny")
# Received: name: Bob, pet: Fluffy, the bunny


# Exercises - Lvl 3
# 1 - Write a function called is_prime, which checks if a number is prime.
def is_prime(n):
    if type(n) != int or n <= 1:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
        else:
            return True
print(is_prime(5))
print(is_prime(25))
print(is_prime(1))

# 2 - Write a functions which checks if all items are unique in the list
def is_unique(lst):
    return len(lst) == len(set(lst))
print(is_unique([1, 2, 3, 4]))
print(is_unique([1, 2, 2, 3, 4]))

# 3 - Write a function which checks if all the items of the list are of the same data type
def same_type(lst):
    data_type = set()
    for i in lst:
        data_type.add(type(i))
    if len(data_type) == 1:
        return True
    else:
        return False
print(same_type([1, 2, 3, 4]))
print(same_type([1, 2, 'cat', 4]))

# 4 - Write a function which checks if provided variable is a valid python variable
from keyword import iskeyword

def is_valid_variable(name):
    return isinstance(name, str) and name.isidentifier() and not iskeyword(name)
print(is_valid_variable("user_id"))
print(is_valid_variable("21user_id"))
print(is_valid_variable("for"))

# 5 - countries_data file
# Create a function called the most_spoken_languages in the world. 
# It should return 10 or 20 most spoken languages in the world in descending order
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from day_10.countries_data import countries_data
def most_spoken_languages(data, limit=10):
    language_counts = {}
    
    # Count how many countries speak each Language
    for country in data:
        for language in country['languages']:
            language_counts[language] = language_counts.get(language, 0) + 1

    # Sort the languages from highest to lowest count
    sorted_languages = sorted(language_counts.items(), key=lambda item: item[1], reverse=True)

    # Return the top 10 or 20 results
    return sorted_languages[:limit]

print(most_spoken_languages(countries_data, 10))
print(most_spoken_languages(countries_data, 20))

# Create a function called the most_populated_countries. 
# It should return 10 or 20 most populated countries in descending order
def most_populated_countries(data, limit=10):
    sorted_countries = sorted(data, key=lambda country: country['population'], reverse=True)
    
    top_countries = []
    for country in sorted_countries[:limit]:
        top_countries.append({'country': country['name'],
                             'population': country['population']})
    return top_countries
print(most_populated_countries(countries_data))
print(most_populated_countries(countries_data, 20))