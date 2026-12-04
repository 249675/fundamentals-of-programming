# The Olympic medal classification contains the number of gold, silver
# and bronze medals won by each country.
# Write a program that creates a bar chart showing the total number
# of medals won by each country. Add a title and descriptions for
# the x and y axes. Use map() to create arrays of data for the chart.

import matplotlib.pyplot as plt

# Dane medalowe państw.
medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}
]

# map() tworzy listę nazw państw oraz listę sum medali.
countries = list(map(lambda item: item["country"], medals))
total_medals = list(map(lambda item: item["gold"] + item["silver"] + item["bronze"],medals))

# Tworzymy wykres słupkowy.
plt.bar(countries, total_medals)
plt.title("Total Olympic medals by country")
plt.xlabel("Country")
plt.ylabel("Number of medals")
plt.show()
