# Day 6 - Exercises

# Exercises Lvl 1
# 1 - Create an empty tuple
tpl = tuple()

# 2 - Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
brothers = ('John', 'Matt', 'Nick')
sisters = ('Tania', 'Romina', 'Josefa')

# 3 - Join brothers and sisters tuples and assign it to siblings
siblings = brothers + sisters
print(siblings)

# 4 - How many siblings do you have?
print(len(siblings))

# 5 - Modify the siblings tuple and add the name of your father and mother and assign it to family_members
parents = ('Papa', 'Mama')
family_members = parents + siblings
print(family_members)


#Exercises Lvl 2
# 1 - Unpack siblings and parents from family_members
family_members = list(family_members)
parents = family_members[0:2]
siblings = family_members[2:]
print(parents)
print(siblings)

# 2 - Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp.
fruits = ('orange', 'mango', 'apple')
vegetables = ('lettuce', 'celery', 'tomatoe')
animal_products = ('egg', 'cheese', 'meat')
food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)

# 3 - Change the about food_stuff_tp tuple to a food_stuff_lt list
food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt)

# 4 - Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
if len(food_stuff_tp) % 2 == 0:
    print(f"Middle items: {food_stuff_tp[len(food_stuff_tp)//2 - 1]}, {food_stuff_tp[len(food_stuff_tp)//2]}")
else:
    print(f"Middle item: {food_stuff_tp[len(food_stuff_tp)//2]}")

# 5 - Slice out the first three items and the last three items from food_stuff_lt list
first_3_items = food_stuff_lt[0:3]
last_3_items = food_stuff_lt[-3:]
print(first_3_items)
print(last_3_items)

# 6 - Delete the food_stuff_tp tuple completely
del food_stuff_tp

# 7.1 - Check if 'Estonia' is a nordic country
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
# 7.2 - Check if 'Iceland' is a nordic country
print('Iceland' in nordic_countries)