# An array contains numbers from 1 to 20. Write a program that calculates
# and displays their third power. Use map() and an anonymous function.

# Liczby od 1 do 20.
numbers = list(range(1, 21))

# map() podnosi każdą liczbę do trzeciej potęgi.
cubes = list(map(lambda number: number ** 3, numbers))

print(numbers)
print(cubes)
