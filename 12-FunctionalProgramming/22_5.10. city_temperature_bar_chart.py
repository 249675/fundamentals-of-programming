# Measuring stations recorded temperatures in degrees Celsius:
# {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}
# Write a program that creates a bar chart showing temperatures recorded
# in cities. Add a title and descriptions for the x and y axes.
# Tip: use map() to create two arrays of data for the chart.

import matplotlib.pyplot as plt

# Dane: nazwy miast i temperatury.
temperatures = {
    "Krakow": 7,
    "Warszawa": -2,
    "Sopot": 4,
    "Koszalin": -1,
    "Opole": 3
}

# map() tworzy osobne listy nazw miast i wartości temperatur.
cities = list(map(lambda item: item, temperatures.keys())) #keys zwraca klucze z słownika
values = list(map(lambda city: temperatures[city], cities)) #wyszukuje nazwe city i wypluwa temp

# Tworzymy wykres słupkowy.
plt.bar(cities, values) #tworzy wykres słupkowy, Przyjmuje dwa główne argumenty
plt.title("Temperatures in cities")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.show()
