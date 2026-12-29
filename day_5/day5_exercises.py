# Day 5 - Exercises

# 1 - Declare an empty list
lst = list()

# 2 - Declare a list with more than 5 items
num = [1, 2, 3, 4, 5 , 6, 7]

# 3 - Find the length of the list
print(len(num))

# 4 - Get the first item, the middle item and the last item of the list
print("First item: ", num[0])
print("Middle item: ", num[len(num)//2])
last_index = len(num) - 1
print("Last item: ", num[last_index])

#5 - Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
mixed_data_types = ['Jorge', '30ish', '1.7', 'single', '311 Cedar St']

# 6 - Declare a list variable named it_companies and assign initial values :
# Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

# 7 - Print the list using print()
print(it_companies)

# 8 - Print the number of companies in the list
print(len(it_companies))

# 9 - Print the first, middle and last company
print(f"First company: {it_companies[0]}\n"
      f"Middle company: {it_companies[len(it_companies)//2]}\n"
      f"Last company: {it_companies[-1]}")

# 10 - Print the list after modifying one of the companies
it_companies[-1] = 'Mercado Libre'
print(it_companies)

# 11 - Add an IT company to it_companies
it_companies.append('Cisco')
print(it_companies)

# 12 - Insert an IT company in the middle of the companies list
it_companies.insert(len(it_companies)//2, 'Nvidia')
print(it_companies)

# 13 - Change one of the it_companies names to uppercase (IBM excluded!)
it_companies[0] = it_companies[0].upper()
print(it_companies)

# 14 - Join the it_companies with a string '#;  '
print("#; ".join(it_companies))

# 15 - Check if a certain company exists in the it_companies list.
print('Amazon' in it_companies)
print('Apple' in it_companies)

# 16 - Sort the list using sort() method
it_companies.sort()
print(it_companies)

# 17 - Reverse the list in descending order using reverse() method
it_companies.reverse()
print(it_companies)

# 18 - Slice out the first 3 companies from the list
print(it_companies[:3])

# 19 - Slice out the last 3 companies from the list
print(it_companies[-3:])

# 20 - Slice out the middle IT company or companies from the list
print(it_companies[len(it_companies)//2])

# 21 - Remove the first IT company from the list
print(it_companies.pop(0))

# 22 - Remove the middle IT company or companies from the list
print(it_companies.pop(len(it_companies)//2))


# 23 - Remove the last IT company from the list
print(it_companies.pop(-1))

# 24 - Remove all IT companies from the list
print(it_companies.clear())

# 25 - Destroy the IT companies list
del it_companies

# 26 - Join the following lists
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
front_end.extend(back_end)
print(front_end)

# 27 - After joining the lists in question 26. 
# Copy the joined list and assign it to a variable full_stack, then insert Python and SQL after Redux.
full_stack = front_end.copy()
full_stack.insert(5, 'Python')
full_stack.insert(6, 'SQL')
print(full_stack)

# Exercises Lvl 2
# 1 - list of 10 students
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
# Sort the list and find the min and max age
ages.sort()
min_age = ages[0]
max_age = ages[-1]
print("Min age: ", min_age)
print("Max age: ", max_age)

# Add the min age and the max age again to the list
ages.extend([min_age, max_age])
print(ages)

# Find the median age (one middle item or two middle items divided by two)
ages.sort()
if len(ages) % 2 == 0:
    print(f"Median age: {int((ages[len(ages)//2] + ages[len(ages)//2 - 1])/2)}")
else:
    print(f"Median age: {ages[len(ages)//2]}")

# Find the average age (sum of all items divided by their number )
avg_ages = sum(ages)/len(ages)
print("Average ages =", avg_ages)

# Find the range of the ages (max minus min)
print(f"Range = {max_age - min_age}")

# Compare the value of (min - average) and (max - average), use abs() method
print(abs(min_age - avg_ages) == abs(max_age - avg_ages))


# Find the middle country(ies) 
from countries import countries

if len(countries) % 2 == 0:
    print(f"Middle countries: {countries[len(countries)//2 - 1]}, {countries[len(countries)//2]}")
else:
    print(f"Middle country: {countries[len(countries)//2]}")

# Divide the countries list into two equal lists if it is even if not one more country for the first half.
if len(countries) % 2 == 0:
    countries1 = countries[:len(countries)//2]
    countries2 = countries[len(countries)//2:]
else:
    countries1 = countries[:len(countries)//2 + 1]
    countries2 = countries[len(countries)//2 + 1:]

print(len(countries1))
print(len(countries2))


# ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']. 
# Unpack the first three countries and the rest as scandic countries.
c1, c2, c3, *scandic = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
print(c1)
print(c2)
print(c3)
print(scandic)
