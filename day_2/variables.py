# Day 2: 30 Days of Python programming

import math

#Exercises: Level 1
first_name = "Jorge"
last_name = "M."
full_name = f"{first_name} {last_name}"
country = "Chile"
city = "Santiago"
age = "36"
year = "1990"
is_married = False
is_true = True
is_light_on = True
college, school, program = "University of Michigan", "Ross", "MBA"

#Exercises: Level 2
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(college))
print(type(school))
print(type(program))

print(len(first_name))
print(len(first_name) == len(last_name))

num_one = 5
num_two = 4
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_two % num_one
exp = num_one**num_two
floor_division = num_one // num_two

radius = 30
area_of_circle = math.pi * (radius**2)
circum_of_circle = 2 * math.pi * radius
print(f"Area: {area_of_circle}")
print(f"Circumference: {circum_of_circle}")

radius2 = int(input("Radius: "))
area_of_circle2 = math.pi * (radius2**2)
print(f"Area2: {area_of_circle2}")


first_name2 = input("First name: ")
last_name2 = input("Last name: ")
country2 = input("Country: ")
age2 = input("Age: ")


help('keywords')
