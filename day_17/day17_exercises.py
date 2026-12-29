# Day 17 - Exercises

def packing_person_info(**kwargs):
    # check the type of kwargs and it is a dict type
    # print(type(kwargs))
    # Printing dictionary items
    for key in kwargs:
        print(f"{key} = {kwargs[key]}")
    return kwargs

print(packing_person_info(name="Asabeneh",
      country="Finland", city="Helsinki", age=250))

for index, item in enumerate([20, 30, 40]):
    print(index, item)

# 1 - Unpack the first five countries and store them in a variable nordic_countries, store Estonia and Russia in es, and ru respectively
names = ['Finland', 'Sweden', 'Norway','Denmark','Iceland', 'Estonia','Russia']
*nordic_countries, es, ru = names
print(nordic_countries)
print(es)
print(ru)