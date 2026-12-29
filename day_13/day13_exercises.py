# Day 13 - Exercises

# 1 - Filter only negative and zero in the list using list comprehension
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
lst = [i for i in numbers if i <= 0]
print(lst)

# 2 - Flatten the following list of lists of lists to a one dimensional list 
list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat_lst = [number for row in list_of_lists for number in row]
print(flat_lst)

# 3 - Using list comprehension create the following list of tuples
""""""
[(0, 1, 0, 0, 0, 0, 0),
(1, 1, 1, 1, 1, 1, 1),
(2, 1, 2, 4, 8, 16, 32),
(3, 1, 3, 9, 27, 81, 243),
(4, 1, 4, 16, 64, 256, 1024),
(5, 1, 5, 25, 125, 625, 3125),
(6, 1, 6, 36, 216, 1296, 7776),
(7, 1, 7, 49, 343, 2401, 16807),
(8, 1, 8, 64, 512, 4096, 32768),
(9, 1, 9, 81, 729, 6561, 59049),
(10, 1, 10, 100, 1000, 10000, 100000)]
""""""
lst_of_tuples = [(i, i**0, i**1, i**2, i**3, i**4, i**5) for i in range(11)]
print(lst_of_tuples)

# 4 - Flatten the following list to a new list:
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
lst_countries = [[country.upper(), country.upper()[:3], capital.upper()] for sublist in countries for country, capital in sublist]
print(lst_countries)
# output: [['FINLAND','FIN', 'HELSINKI'], ['SWEDEN', 'SWE', 'STOCKHOLM'], ['NORWAY', 'NOR', 'OSLO']]

# 5 - Change the following list to a list of dictionaries
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
lst_of_dicts = [{'country': country.upper(), 'city': city.upper()} for sublist in countries for country, city in sublist]
print(lst_of_dicts)
# output:[{'country': 'FINLAND', 'city': 'HELSINKI'},
# {'country': 'SWEDEN', 'city': 'STOCKHOLM'},
# {'country': 'NORWAY', 'city': 'OSLO'}]

# 6 - Change the following list of lists to a list of concatenated strings
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
lst_concats = [f"{name}, {last_name}" for sublist in names for name, last_name in sublist]
print(lst_concats)
# output: ['Asabeneh Yetaeyeh', 'David Smith', 'Donald Trump', 'Bill Gates']

# 7 - Write a lambda function which can solve a slope or y-intercept of linear functions
slope = lambda x1, y1, x2, y2: (y2 - y1)/(x2 - x1)
print(slope(1,1,2,2))