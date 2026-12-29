# Day 20 - Exercises

from mypackage import arithmetics, greet

arithmetics.subtract(5, 3)

# Exercises
# 1 - read text from webpage and return most frequent words

import requests
import re
import json

def most_frequent_words(url, n):
    response = requests.get(url)
    txt = response.text

    start = txt.find('*** START OF THE PROJECT GUTENBERG EBOOK ROMEO AND JULIET ***')
    end = txt.find('*** END OF THE PROJECT GUTENBERG EBOOK ROMEO AND JULIET ***')
    txt = txt[start:end]

    words = re.findall(r"\b[a-z]+\b", txt.lower())
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1

    return sorted(word_count.items(), key=lambda item: item[1], reverse=True)[:n]

print(most_frequent_words('https://www.gutenberg.org/cache/epub/1112/pg1112.txt', 10))

# 2 - read cats API and find
# i. the min, max, mean, median, standard deviation of cats' weight in metric units
# ii. the min, max, mean, median, standard deviation of cats' lifespan in years

cats_api = 'https://api.thecatapi.com/v1/breeds'
response = requests.get(cats_api, headers={"x-api-key": "live_zLwV0CU1l2T6bXWp5N10o5FeTi8ezXpWxrZ3sZp6cgUYRCz3LUWbHRK4IHG5OeVa"})
print(response.status_code)
cats = response.json()
print(cats[:1])

# find midpoint of the range
def get_midpoint(range_str):
    if not range_str:
        return None
    nums = [float(n) for n in re.findall(r"\d+\.?\d*", str(range_str))]
    if not nums:
        return None
    total = arithmetics.add_numbers(*nums)
    return arithmetics.division(total, len(nums))

def summarize(data, label):
    n  = len(data)
    sorted_data = sorted(data)

    minimum = min(data)
    maximum = max(data)

    total = arithmetics.add_numbers(*data)
    mean = arithmetics.division(total, n)

    mid = n // 2
    if arithmetics.remainder(n, 2) == 1:
        median = sorted_data[mid]
    else:
        median = arithmetics.division(arithmetics.add_numbers(sorted_data[mid - 1], sorted_data[mid]), 2)

    squared_diffs = [arithmetics.power(arithmetics.subtract(x, mean), 2) for x in data]
    variance = arithmetics.division(arithmetics.add_numbers(*squared_diffs), n)
    std_dev = arithmetics.power(variance, 0.5)

    print(f"--- {label} ---")
    print(f"Min:    {minimum:.2f}")
    print(f"Max:    {maximum:.2f}")
    print(f"Mean:   {mean:.2f}")
    print(f"Median: {median:.2f}")
    print(f"Std:    {std_dev:.2f}\n")

# Extract Metrics
weights = []
lifespans = []

for cat in cats:
    w = get_midpoint(cat.get('weight', {}).get('metric'))
    if w is not None:
        weights.append(w)

    ls = get_midpoint(cat.get('life_span'))
    if ls is not None:
        lifespans.append(ls)

summarize(weights, 'Weight (Metric - kg)')
summarize(lifespans, 'Lifespan (Years)')

# iii. Create a frequency table of country and breed of cats
country_breed_freq = {}
for cat in cats:
    country = cat.get('origin') or 'Unknown'
    breed = cat.get('name') or 'Unknown'
    pair = (country, breed)
    country_breed_freq[pair] = arithmetics.add_numbers(country_breed_freq.get(pair, 0), 1)

print('--- Frequency Table: Country and Breed ---')
print(f"{'Country':<25} | {'Breed':<25} | {'Count'}")
print('-' * 60)
for (country, breed), count in sorted(country_breed_freq.items()):
    print(f"{country:<25} | {breed:<25} | {count}")
print()


# 3 - Countries API
# i. 10 largest countries
response = requests.get('https://api.restcountries.com/countries/v5', 
                        headers={'Authorization': 'Bearer rc_live_7a316c44432f44049395272212d94020'})
countries_data = response.json().get('data', {}).get('objects', [])

countries_area = [(c.get('names', {}).get('common') or 'Unknown', c.get('area', {}).get('kilometers') or 0,)
                  for c in countries_data]

largest_10 = sorted(countries_area, key=lambda item: item[1], reverse=True)[:10]

print('--- 10 Largest Countries (by Area) ---')
print(f"{'Rank':<5} | {'Country':<25} | {'Area (sq km)'}")
for rank, (name, area) in enumerate(largest_10, start=1):
    print(f"{rank:<5} | {name:<25} | {area:,.2f}")
print()

# ii. 10 most spoken languages
language_counts = {}

for c in countries_data:
    for lang in c.get('languages') or []:
        lang_name = lang.get('name')
        if lang_name:
            language_counts[lang_name] = language_counts.get(lang_name, 0) + 1

top10_spoken_langs = sorted(language_counts.items(), key=lambda item: item[1], reverse=True)[:10]
print("--- 10 Most Spoken Languages ---")
for rank, (lang, count) in enumerate(top10_spoken_langs, start=1):
    print(f"{rank:<5} | {lang:<25} | {count}")

# iii. Total number of countries
print("\nTotal number of languages: {len(language_counts)}")

# 4 - UCI is one of the most common places to get data sets for data science and machine learning. Read the content of UCL
from bs4 import BeautifulSoup

response_uci = requests.get('https://archive.ics.uci.edu/datasets')
soup = BeautifulSoup(response_uci.text, 'html.parser')
print('Page Title:', soup.title.get_text(strip=True))
print('-' * 60)

# Extract dataset titles and descriptions
dataset_links = soup.find_all('a', href=lambda href: href and href.startswith('/dataset/'))

seen = set()
datasets = []

for link in dataset_links:
    name = link.get_text(strip=True)
    href = link.get('href')
    if name and href not in seen:
        seen.add(href)
        # Grab parent card text for summary details (instance, features, task)
        card = link.find_parent('div')
        details = (card.get_text(' | ', strip=True) if card else 'No details available')
        datasets.append((name, details))

print(f"Datasets extracted on page: {len(datasets)}\n")
for idx, (name, details) in enumerate(datasets, start=1):
    print(f"{idx}. {name}")
    print(f"    {details}\n")