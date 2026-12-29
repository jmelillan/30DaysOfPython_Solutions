# Day 19 - Exercises


with open('reading_file_example.txt','w') as f:
    f.write('This text will be written in a newly created file')



import json
# JSON
person_json = '''{
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}'''
# let's change JSON to dictionary
person_dct = json.loads(person_json)
print(type(person_dct))
print(person_dct)
print(person_dct['name'])


# python dictionary
person = {
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScrip", "React", "Python"]
}
# let's convert it to  json
person_json = json.dumps(person, indent=4) # indent could be 2, 4, 8. It beautifies the json
print(type(person_json))
print(person_json)

with open('json_example.json', 'w', encoding='utf-8') as f:
    json.dump(person, f, ensure_ascii=False, indent=4)


import csv
with open('csv_example.csv') as f:
    csv_reader = csv.reader(f, delimiter=',') # we use, reader method to read csv
    line_count = 0
    for row in csv_reader:
        if line_count == 0:
            print(f'Column names are :{", ".join(row)}')
            line_count += 1
        else:
            print(
                f'\t{row[0]} is a teachers. He lives in {row[1]}, {row[2]}.')
            line_count += 1
    print(f'Number of lines:  {line_count}')


# Exercises - Lvl 1
# 1 - Write a function which count number of lines and number of words in a text
# i. Read obama_speech.txt file and count number of lines and words
def count_linesandwords(file):
    with open(file) as f:
        lines = f.readlines()
        words = 0
        for line in lines:
            words_list = line.split()
            words += len(words_list)
        return len(lines), words
lines, words = count_linesandwords('obama_speech.txt')
print(f"lines: {lines}, words: {words}")

# 2 - Read the countries_data.json data file in data directory, create a function that finds the ten most spoken languages
def most_spoken_languages(filename, top_n=10):
    with open(filename, encoding='utf-8') as f:
        countries = json.load(f)

    counts = {}
    for country in countries:
        for lang in country['languages']:
            counts[lang] = counts.get(lang, 0) + 1

    sorted_langs = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    result = []
    
    for lang, count in sorted_langs[:top_n]:
        result.append((count, lang))
    
    return result

print(most_spoken_languages('countries_data.json'))

# 3 - Read the countries_data.json data file in data directory, create a function that creates a list of the ten most populated countries
def most_populated_countries(filename, top_n=10):
    f = open(filename, encoding='utf-8')
    countries = json.load(f)
    f.close()

    sorted_countries = sorted(countries, key=lambda country: country['population'], reverse=True)

    result = []
    for country in sorted_countries[:top_n]:
        result.append({'country': country['name'], 'population': f"{country['population']:,}"})

    return result

print(most_populated_countries('countries_data.json'))


# Exercises - Lvl 2
# 1 - Extract all incoming email addresses as a list from the email_exchange_big.txt 
import re
def get_emails(filename: str) -> list[str]:
    with open(filename, encoding='utf-8') as f:
        txt = f.read()

    pattern = r"^From:\s*([\w\.-]+@[\w\.-]+\.\w+)"
    return list(set(re.findall(pattern, txt, flags=re.MULTILINE)))

print(get_emails('email_exchanges_big.txt'))

# 2 - Find the most common words in the English language. Call the name of your function find_most_common_words, 
# it will take two parameters - a string or a file and a positive integer, indicating the number of words. 
# Your function will return an array of tuples in descending order
def find_most_common_words(filename: str, n: int) -> list[tuple]:
    with open(filename, "r", encoding='utf-8') as f:
        txt: str = f.read().lower()

    pattern = r"\b[a-z]+\b"
    words = re.findall(pattern, txt)
    
    # Count number of times of each word with a dictionary
    word_count: dict[str, int] = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1

    # Convert dictionary to list of tuples
    words_list = []
    for word, count in word_count.items():
        words_list.append((count,word))

    # return sorted list in descending order
    return sorted(words_list, reverse=True)[:n]

print(find_most_common_words('obama_speech.txt', 5))

# 4 - 