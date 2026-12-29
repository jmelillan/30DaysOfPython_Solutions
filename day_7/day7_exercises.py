# Day 7 - Exercises

# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]


# Exercises - Lvl 1
# 1 - Find the length of the set it_companies
print(len(it_companies))

# 2 - Add 'Twitter' to it_companies
it_companies.add('Twitter')
print(it_companies)

# 3 - Insert multiple IT companies at once to the set it_companies
it_companies.update(['Nvidia', 'Cisco', 'OpenAI'])
print(it_companies)

# 4 - Remove one of the companies from the set it_companies
it_companies.remove('Cisco')
print(it_companies)

# 5 - What is the difference between remove and discard
"""
remove() --> If the element is not a member, raise a KeyError.
discard() --> Unlike set.remove(), the discard() method does not raise an exception when an element is missing from the set.
"""

# Exercises - Lvl 2
# 1 - Join A and B
print(A.union(B))

# 2 - Find A intersection B
print(A.intersection(B))

# 3 - Is A subset of B
print(A.issubset(B))

# 4 - Are A and B disjoint sets
print(A.isdisjoint(B))

# 5 - Join A with B and B with A
print(A.union(B))
print(B.union(A))

# 6 - What is the symmetric difference between A and B
print(A.symmetric_difference(B))

# 7 - Delete the sets completely
del A, B, it_companies


# Exercises - Lvl 3
# 1 - Convert the ages to a set and compare the length of the list and the set, which one is bigger?
st_age = set(age)
print(len(age))
print(len(st_age))

# 2 - Explain the difference between the following data types: string, list, tuple and set
""" 
String: Immutable text. 
List: Mutable ordered collection. 
Tuple: Immutable ordered collection. 
Set: Mutable unordered unique elements.
 """

# 3 - I am a teacher and I love to inspire and teach people. 
# How many unique words have been used in the sentence? Use the split methods and set to get the unique words
sentence = 'I am a teacher and I love to inspire and teach people'
sentence = set(sentence.strip().split(" "))
print(f"Unique words: {len(sentence)}")
