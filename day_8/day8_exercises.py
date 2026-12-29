# Day 8 - Exercises

# 1 - Create an empty dictionary called dog
dog = {}

# 2 - Add name, color, breed, legs, age to the dog dictionary
dog['name'] = 'Pablo'
dog['color'] = 'white'
dog['breed'] = 'maltees'
dog['legs'] = 'short'
dog['age'] = 12
print(dog)

# 3 - Create a student dictionary and add first_name, last_name, gender, age, marital status,
# skills, country, city and address as keys for the dictionary
student = dict()
student['first_name'] = 'Alejo'
student['last_name'] = 'M.'
student['gender'] = 'male'
student['age'] = 25
student['marital status'] = 'single'
student['skills'] = ['Math', 'English', 'Python', 'C', 'Excel']
student['country'] = 'Chile'
student['city'] = 'Santiago'
student['address'] = {'street': '311 Cedar St',
                      'zip_code': '98121'}
print(student)

# 4 - Get the length of the student dictionary
print(len(student))

# 5 - Get the value of skills and check the data type, it should be a list
print(student['skills'], type(student['skills']))

# 6 - Modify the skills values by adding one or two skills
student['skills'].append('Retail')
student['skills'].append('Consulting')
print(student['skills'])

# 7 - Get the dictionary keys as a list
print(student.keys())

# 8 - Get the dictionary values as a list
print(student.values())

# 9 - Change the dictionary to a list of tuples using items() method
print(student.items())

# 10 - Delete one of the items in the dictionary
print(student.pop('gender'))

# 11 - Delete one of the dictionaries
del student