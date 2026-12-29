# Day 14 - Exercises
from functools import reduce

countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Exercises - Lvl 1
# 1 - Explain the difference between map, filter, and reduce
"""
map() transforms each element from an iterable, returns iterable
filter() selects elements based on a condition (bool), returns iterable
reduce() combines elements into a single value, returns val
 """

# 2 - Explain the difference between higher order function, closure and decorator
"""
higher_order_func() takes or returns a function
closure() nested function remembers vars from outer scope even after outer exits
decorator() wraps a function to modify/extend its behavior without changing its code
"""

# 3 - Define a call function before map, filter or reduce, see examples
# map()
def add_five(n):
    return n + 5
print(list(map(add_five, numbers)))

# filter()
def name_starts(initial):
    if initial.startswith('A'):
        return True
    return False
print(list(filter(name_starts, names)))

# reduce()
def substract_nums(a, b):
    return a - b
print(reduce(substract_nums, numbers))

# 4 - Use for loop to print each country in the countries list
for i in countries:
    print(i)
print()

# 5 - Use for to print each name in the names list
for i in names:
    print(i)
print()

# 6 - Use for to print each number in the numbers list
for i in numbers:
    print(i)
print()


# Exercises - Lvl 2
# 1 - Use map to create a new list by changing each country to uppercase in the countries list
countries_uppercase = list(map(lambda x: x.upper(), countries))
print(countries_uppercase)

# 2 - Use map to create a new list by changing each number to its square in the numbers list
num_square = list(map(lambda x: x**2, numbers))
print(num_square)

# 3 - Use map to change each name to uppercase in the names list
print(list(map(lambda x: x.upper(), names)))

# 4 - Use filter to filter out countries containing 'land'
def filter_countries(c):
    if 'land' not in c:
        return True
    return False
print(list(filter(filter_countries, countries)))

# 5 - Use filter to filter out countries having exactly six characters
print(list(filter(lambda x: (len(x) != 6), countries)))

# 6 - Use filter to filter out countries containing six letters and more in the country list
print(list(filter(lambda x: (len(x) < 6), countries)))

#7 - Use filter to filter out countries starting with an 'E'
print(list(filter(lambda x: not x.startswith('E'), countries)))

# 8 - Chain two or more list iterators (eg. arr.map(callback).filter(callback).reduce(callback))
print(list(filter(lambda x: 'LAND' not in x, list(map(lambda y: y.upper(), countries)))))

# 9 - Declare a function called get_string_lists which takes a list as a parameter 
# and then returns a list containing only string items
def get_string_lists(lst):
    return list(filter(lambda x: isinstance(x, str), lst))
print(get_string_lists([1, 2, '3', '4']))

# 10 - Use reduce to sum all the numbers in the numbers list
print(reduce(lambda x, y: int(x) + int(y), numbers))

# 11 - Use reduce to concatenate all the countries and to produce this sentence: 
# Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries
def concat_countries(accum, country):
    if country == countries[-1]:
        return f"{accum}, and {country} are north European countries"
    return f"{accum}, {country}"
print(reduce(concat_countries, countries))

# alternative with lambda function
print(reduce(lambda acc, c: f"{acc}, and {c}" if c == countries[-1] else f"{acc}, {c}", countries)
      + " are north European countries")

# 12 - Declare a function called categorize_countries that returns a list of countries with some common pattern 
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from day_10.countries import countries as cnt_list
def categorize_countries(lst):
    return list(filter(lambda x: "ia" in x, lst))
print(categorize_countries(cnt_list))

# 13 - Create a function returning a dictionary, where keys stand for starting letters of countries 
# and values are the number of country names starting with that letter
def count_countries_letter(lst):
    result = {}
    list(map(lambda country: result.update({country[0].upper(): result.get(country[0].upper(),0) + 1}),
             filter(None, lst)))
    return result
print(count_countries_letter(cnt_list))

# 14 - Declare a get_first_ten_countries function - it returns a list of first ten countries 
# from the countries list in the data folder
def get_first_ten_countries(lst):
    return lst[:10]
print(get_first_ten_countries(cnt_list))

# 15 - Declare a get_last_ten_countries function that returns the last ten countries in the countries list
def get_last_ten_countries(lst):
    return lst[-10:]
print(get_last_ten_countries(cnt_list))


# Exercises - Lvl 3
# countries.data file
from day_10.countries_data import countries_data as cnt_data

# 1 - Sort countries by name, by capital, by population
def sort_byname(lst):
    return sorted(lst, key=lambda x: x["name"])
print(sort_byname(cnt_data))

def sort_byname(lst):
    return sorted(lst, key=lambda x: x["capital"])
print(sort_byname(cnt_data))

def sort_byname(lst):
    return sorted(lst, key=lambda x: x["population"])
print(sort_byname(cnt_data))

# 2 - Sort out the ten most spoken languages by location.
def sort_ten_langs(country_dict):
    lang_counts = {}
    for country in country_dict:
        for language in country.get("languages", []):
            lang_counts[language] = lang_counts.get(language, 0) + 1

    return sorted(lang_counts.items(), key = lambda item: item[1], reverse = True)[:10]
print(sort_ten_langs(cnt_data))

# 3 - Sort out the ten most populated countries
def get_ten_most_populated_countries(lst):
    top_ten = sorted(lst, key=lambda c: c["population"], reverse=True)[:10]
    
    # Formats as a list of dictionaries with name and population
    return list(map(lambda c: {"country": c["name"], "population": c["population"]}, top_ten))

print(get_ten_most_populated_countries(cnt_data))

# alternative

#def sort_population10(countries: list[dict]) -> list[dict]:
#    return sorted(countries, key=lambda x: x["population"], reverse = True)[:10]
#print(sort_population10(cnt_data))
