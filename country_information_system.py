countries = [
    {
        'name': 'India',
        'capital': 'New Delhi',
        'population': 1430000000,
        'continent': 'Asia'
    },
    {
        'name': 'Japan',
        'capital': 'Tokyo',
        'population': 124000000,
        'continent': 'Asia'
    },
    {
        'name': 'Australia',
        'capital': 'Canberra',
        'population': 27000000,
        'continent': 'Australia'
    },
    {
        'name': 'Brazil',
        'capital': 'Brasilia',
        'population': 212000000,
        'continent': 'South America'
    },
    {
        'name': 'China',
        'capital': 'Beijing',
        'population': 1400000000,
        'continent': 'Asia'
    },
    {
        'name': 'Germany',
        'capital': 'Berlin',
        'population': 84000000,
        'continent': 'Europe'
    }
]

# -----------------------------
# Title
# -----------------------------
def title():
    print("COUNTRY INFORMATION SYSTEM")
    print("--------------------------------")

# -----------------------------
# Show all countries
# -----------------------------
def show_all_countries():
    print("All Countries:")
    for country in countries:
        print(country['name'])

# -----------------------------
# Search a country
# -----------------------------
def search_country(country_name):
    for country in countries:
        if country['name'] == country_name:
            print("Country Found")
            print("Name:", country['name'])
            print("Capital:", country['capital'])
            print("Population:", country['population'])
            print("Continent:", country['continent'])

# -----------------------------
# Highest population
# -----------------------------
def highest_population():
    highest = countries[0]

    for country in countries:
        if country['population'] > highest['population']:
            highest = country

    print("Highest Population Country")
    print("Country:", highest['name'])
    print("Population:", f'{highest['population']},')

# -----------------------------
# Lowest population
# -----------------------------
def lowest_population():
    lowest = countries[0]

    for country in countries:
        if country['population'] < lowest['population']:
            lowest = country

    print("Lowest Population Country")
    print("Country:", lowest['name'])
    print("Population:", lowest['population'])

# -----------------------------
# Total population
# -----------------------------
def total_population():
    total = 0

    for country in countries:
        total += country['population']

    print("Total Population:", total)

# -----------------------------
# Average population
# -----------------------------
def average_population():
    total = 0

    for country in countries:
        total += country['population']

    average = total / len(countries)

    print("Average Population:", round(average, 2))

# -----------------------------
# Countries by continent
# -----------------------------
def countries_by_continent(continent_name):
    print("Countries in", continent_name)

    for country in countries:
        if country['continent'] == continent_name:
            print(country['name'])

# -----------------------------
# Function Calls
# -----------------------------
title()

print()

show_all_countries()

print()

search_country("India")

print()

highest_population()

print()

lowest_population()

print()

total_population()

print()

average_population()

print()

countries_by_continent("Asia")