# Measuring stations recorded temperatures in degrees Celsius:
# {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}
# Write a program that displays the names of towns where positive
# temperatures were recorded. Use anonymous and filter() functions.

# Słownik zawiera miasto i zmierzoną temperaturę.
temperatures = {
    "Krakow": 7,
    "Warszawa": -2,
    "Sopot": 4,
    "Koszalin": -1,
    "Opole": 3
}

# filter() wybiera nazwy miast, w których temperatura jest dodatnia.
positive_cities = list(filter(lambda city: temperatures[city] > 0, temperatures))

print(positive_cities)