import math

# Assign values to variables
# 1 - Declare age as integer variable
age = 36
# 2 - Declare height as float variable
height1 = 1.69
# 3 - Declare variable that store a complex number
complex_num = 1+4j
print("Age: ", age)
print("Height: ", height1)
print("Complex number: ", complex_num)

# 4 - Calculate area of a triangle
base = int(input("What is the base of the triangle? "))
height2 = int(input("What is the height of the triangle? "))
area_of_triangle = 0.5 * base * height2
print("The area of the triangle is:", int(area_of_triangle))

# 5 - Calculate perimeter of a triangle
a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))
perimeter_of_triangle = a + b + c
print("The perimeter of the triangle is: ", perimeter_of_triangle)

# 6 - Calculate area and perimeter of rectangle
length = int(input("Length: "))
width = int(input("Width: "))
area_of_rectangle = length * width
perimeter_of_rectangle = 2 * (length + width)
print("Area of rectangle: ", area_of_rectangle)
print("Perimeter of rectangle: ", perimeter_of_rectangle)

# 7 - Calculate metrics of circle
radius = float(input("Radius: "))
area_of_circle = math.pi * (radius**2)
circ_of_circle = 2 * math.pi * radius
print("Area of circle: ", area_of_circle)
print("Circumference of circle: ", circ_of_circle)

# 8 - Calculate slope, x-intercept, y-intercept of y = 2x -2
print("Slope = 2")
print("x-intercept = 1")
print("y-intercept = -2")

# 9 - Find slope and euclidean distance between (2,2) and (6,10)
x1, y1, x2, y2 = 2, 2, 6, 10
slope = (y2-y1)/(x2-x1)
print("Slope =", slope)
eucl_distance = ((x1-x2)**2+(y1-y2)**2)**0.5
print(f"Euclidean distance = {eucl_distance:.2f}")

# 10 - Compare the slopes in tasks 8 and 9
print(2 == int(slope))

# 11 - Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0
for x in range(-10,10):
    y = x**2 + 6*x + 9
    if y == 0:
        print("Solution: y is 0 when x =", x)
        break

# 12 - Find the length of 'python' and 'dragon' and make a falsy comparison statement
print(len("python") != len("dragon"))

# 13 - Use and operator to check if 'on' is found in both 'python' and 'dragon'
print('on' in 'python' and 'on' in 'dragon')

# 14 - I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
print("jargon" in "I hope this course is not full of jargon.")

# 15 - There is no 'on' in both dragon and python
print('on' not in 'dragon' and 'on' not in 'python')

# 16 - Find the length of the text python and convert the value to float and convert it to string
print(str(float(len("python"))))

# 17 - Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
print("Even" if int(input("Enter integer: ")) % 2 == 0 else "Odd")

# 18 - Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
print((7 // 3) == int(2.7))

# 19 - Check if type of '10' is equal to type of 10
print(type('10') == type(10))

# 20 - Check if int('9.8') is equal to 10
print(int(9.8) == 10)

# 21 - Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
hours = int(input("Hours per week: "))
rate_per_hr = int(input("Rate per hour: "))
rate_per_person = hours * rate_per_hr
print("Your weekly earning is:", rate_per_person)

# 22 - Write a script that prompts the user to enter number of years. 
# Calculate the number of seconds a person can live. Assume a person can live hundred years
years = int(input("Enter number of years you have lived: "))
total_seconds = years * 365 * 24 * 60 * 60
print(f"You have lived for {total_seconds} seconds")

# 23 - Write a Python script that displays the following table
for i in range(1,6):
    print(i, i**0, i**1, i**2, i**3)