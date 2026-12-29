# Day 10 - Exercises

# Exercises - Lvl 1
# 1 - Iterate 0 to 10 using for loop, do the same using while loop
for number in range(11):
    print(number, end=" ")
print("")
count = 0;
while count < 11:
    print(count, end=" ")
    count += 1
print("\n")

# 2 - Iterate 10 to 0 using for loop, do the same using while loop
for number in range(10,-1,-1):
    print(number, end=" ")
print("")
count = 10;
while count >= 0:
    print(count, end=" ")
    count -= 1
print("\n")

# 3 - print triangle of #
for row in range(7):
    for col in range(row + 1):
        print("#", end="")
    print("")
print("")

for row in range(1,8):
    print("#"*row)
print()

# 4 - Nested loops
for row in range(8):
    for col in range(8):
        print("#", end=" ")
    print()
print()

# 5 - print patern i x i = product
for i in range(11):
    print(f"{i} x {i} = {i*i}")

# 6 - Iterate through the list, ['Python', 'Numpy','Pandas','Django', 'Flask'] 
# using a for loop and print out the items
skills = ['Python', 'Numpy','Pandas','Django', 'Flask']
for i in skills:
    print(i)

# 7 - Use for loop to iterate from 0 to 100 and print only even numbers
for i in range(101):
    if i % 2 == 0:
        print(i)

# 8 - Use for loop to iterate from 0 to 100 and print only odd numbers
for i in range(101):
    if i % 2 !=0:
        print(i)


# Exercises - Lvl 2
# 1 - Use for loop to iterate from 0 to 100 and print the sum of all numbers
total = 0
for i in range(101):
    total += i
print(f"The sum of all numbers is {total}")

# 2 - Use for loop to iterate from 0 to 100 and print the sum of all evens and the sum of all odds
sum_even = 0
sum_odds = 0
for i in range(101):
    if i % 2 == 0:
        sum_even += i
    else:
        sum_odds += i
print(f"The sum of all evens is {sum_even}. And the sum of all odds is {sum_odds}.")


# Exercises - Lvl 3
# 1 - Go to the data folder and use the countries.py file. 
# Loop through the countries and extract all the countries containing the word land
from countries import countries
for i in countries:
    if 'land' in i:
        print(i)

# This is a fruit list, ['banana', 'orange', 'mango', 'lemon'] reverse the order using loop
fruits = ['banana', 'orange', 'mango', 'lemon']
fruits2 = []
for i in range(len(fruits)-1,-1,-1):
        fruits2.append(fruits[i])
print(fruits2)

fruits3 = []
for i in range(len(fruits)):
    fruits3.append(fruits.pop())
print(fruits3)

# 3 - countries-data.py file
from countries_data import countries_data as c_data
# What are the total number of languages in the data
total_languages = set()
language_count = {}

for country in c_data:
    for lang in country['languages']:
        total_languages.add(lang)
        if lang in language_count:
            language_count[lang] = language_count[lang] + 1
        else:
            language_count[lang] = 1
print("Total number of languages:", len(total_languages))

# Find the ten most spoken languages from the data
sorted_languages = sorted(language_count.items(), key=lambda x: x[1], reverse=True)
print("\nTen most spoken languages:")
for lang, count in sorted_languages[:10]:
    print(f"{lang}: {count} countries")

# Find the 10 most populated countries in the world
sorted_population = sorted(c_data, key=lambda x: x['population'], reverse=True)
print("\nTen most populated countries:")
for country in sorted_population[:10]:
    print(f"{country['name']}: {country['population']:,}")