# Day 18 - Exercises

import re

# Exercises - Lvl 1
# 1 - What is the most frequent word in the following paragraph?
paragraph = ("I love teaching. If you do not love teaching what else can you love. "
             "I love Python if you do not love something which can give you all the "
             "capabilities to develop an application what else can you love.")

words = re.findall(r"\b\w+\b", paragraph)
result = []
for word in set(words):
    result.append((words.count(word), word))
result = sorted(result, reverse=True)
print(result)

# 2 - The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 
# in the negative direction, 0 at origin, 4 and 8 in the positive direction. 
# Extract these numbers from this whole text and find the distance between the two furthest particles
txt = ("The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 "
       "in the negative direction, 0 at origin, 4 and 8 in the positive direction.")

points_str = re.findall(r"-?\d+", txt)
points = [int(num) for num in points_str]
distance = max(points) - min(points)
print("Extracted points:", points)
print("Furthest distance:", distance)


# Exercises - Lvl 2
# 1 - Write a pattern which identifies if a string is a valid python variable
def is_valid_variable(name):
    return bool(re.match(pattern, name))

pattern = r"^[a-zA-Z_][a-zA-Z0-9_]*$"

print(is_valid_variable("first_name"))
print(is_valid_variable("first-name"))
print(is_valid_variable("1first_name"))
print(is_valid_variable("_firstname"))


# Exercises - Lvl 3
# 1 - Clean the following text. After cleaning, count three most frequent words in the string
sentence = ("%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re "
            "rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re "
            "interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?")

def clean_sentence(s):
    return re.sub(r"[^a-zA-Z0-9\s.?]", "", s)


def most_frequent_words(s):
    words = re.findall(r"\b\w+\b", s)
    word_counts = {}

    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1

    counted_words = []
    for word, count in word_counts.items():
        counted_words.append((count, word))

    counted_words.sort(reverse=True)

    return counted_words[:3]

print(clean_sentence(sentence))
print(most_frequent_words(clean_sentence(sentence)))