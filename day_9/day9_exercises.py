# Day 9 - Exercises

# Exercises - Lvl 1
# 1 - Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. 
# If below 18 give feedback to wait for the missing amount of years
age = int(input("Enter your age: "))
if age >= 18:
    print("You are old enough to drive.")
else:
    print(f"You need {18 - age} more years to learn to drive.")

# 2 - Compare the values of my_age and your_age using if … else
my_age = int(input("Enter your age: "))
your_age = int(input("Enter your age: "))
if your_age > my_age:
    if your_age - my_age <= 1:
        print(f"You are 1 year older than me.")
    else:
        print(f"You are {your_age - my_age} years older than me.")
elif your_age < my_age:
    if my_age - your_age <= 1:
        print(f"You are 1 year younger than me.")
    else:
        print(f"You are {my_age - your_age} years younger than me.")
else:
    print("We have the same age.")

# 3 - Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, 
# if a is less b return a is smaller than b, else a is equal to b
a = int(input("Number: "))
b = int(input("Number: "))
if a > b:
    print(f"{a} is greater than {b}")
elif a < b:
    print(f"{a} is smaller than {b}")
else:
    print(f"{a} is equal to {b}")


# Exercises - Lvl 2
# 1 - Convert grades of students
grade = int(input("What's your grade? "))
if 90 <= grade <= 100:
    print("Grade: A")
elif 80 <= grade <= 89:
    print("Grade: B")
elif 70 <= grade <= 79:
    print("Grade: C")
elif 60 <= grade <= 69:
    print("Grade: D")
elif 0 <= grade <= 59:
    print("Grade: F")
else:
    print("Incorrect score entered.")

# 2 - Get the month from user input then check if the season is Autumn, Winter, Spring or Summer. 
# If the user input is: September, October or November, the season is Autumn. 
# December, January or February, the season is Winter. March, April or May, the season is Spring 
# June, July or August, the season is Summer
month = input("Month: ").lower()
if month in ['september','october', 'november']:
    print("Season: Autumn")
elif month in ['december', 'january', 'february']:
    print("Season: Winter")
elif month in ['march', 'april', 'may']:
    print("Season: Spring")
elif month in ['june', 'july', 'august']:
    print("Season: Summer")

# 3 - If a fruit doesn't exist in the list add the fruit to the list and print the modified list. 
# If the fruit exists print('That fruit already exist in the list')
fruits = ['banana', 'orange', 'mango', 'lemon']
new_fruit = input("Fruit: ").lower()
if new_fruit in fruits:
    print("That fruit already exists in the list")
else:
    fruits.append(new_fruit)
print(fruits)


# Exercises - Lvl 3
# 1 - person dictionary
person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }
# Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
if 'skills' in person.keys():
    if len(person['skills']) % 2 == 0:
        print(f"Middle skills: {person['skills'][len(person['skills'])//2 - 1]}, {person['skills'][len(person['skills'])//2]}")
    else:
        print(f"Middle skill: {person['skills'][len(person['skills'])//2]}")
else:
    print("'skills' key does not exist.")

# Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
if 'skills' in person.keys():
    if 'Python' in person['skills']:
        print(person['skills'][person['skills'].index('Python')])
else:
    print("'skills' key does not exist.")

# If a person skills has only JavaScript and React, print('He is a front end developer'), 
# if the person skills has Node, Python, MongoDB, print('He is a backend developer'), 
# if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), 
# else print('unknown title') - for more accurate results more conditions can be nested!
skills = set(person['skills'])
print(skills)
if skills == {'Javascript', 'React'}:
    print("He is a front end developer")
elif skills == {'Node', 'Python', 'MongoDB'}:
    print("He is a backend developer")
elif {'React', 'Node', 'MongoDB'}.issubset(skills):
    print("He is a fullstack developer")
else:
    print("unknown title")

# If the person is married and if he lives in Finland: print Asabeneh Yetayeh lives in Finland. He is married.
if person['is_married'] == True:
    print(f"{person['first_name']} {person['last_name']} lives in {person['country']}. He is married.")