# The Olympic medal classification is:
# Denmark: 2 gold, 4 silver, 6 bronze
# Finland: 5 gold, 0 silver, 4 bronze
# USA: 12 gold, 5 silver, 11 bronze
# Peru: 0 gold, 1 silver, 7 bronze
# Display countries that have won at least 10 medals.
# Use anonymous and filter() functions.

# Dane medalowe państw.
medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}
]

# filter() zostawia państwa z co najmniej 10 medalami łącznie.
selected_countries = list(filter(lambda country: country["gold"] + country["silver"] + country["bronze"] >= 10,medals))

print("COUNTRIES WITH AT LEAST 10 MEDALS")
for country in selected_countries:
    print(f'{country["country"]}: {country["gold"]},{country["silver"]},{country["bronze"]}')
