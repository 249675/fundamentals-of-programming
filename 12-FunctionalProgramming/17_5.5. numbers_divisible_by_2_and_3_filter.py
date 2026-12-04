# An array contains numbers from 1 to 20. Write a program that displays
# only numbers divisible by 2 and 3 without remainder.
# Use filter() and an anonymous function.

# Liczby od 1 do 20.
numbers = list(range(1, 21))

# filter() zostawia liczby podzielne bez reszty przez 2 i przez 3.
selected = list(filter(lambda number: number % 2 == 0 and number % 3 == 0, numbers))

print(selected)
