# Define an anonymous function is_even(number) that checks whether
# a number is even. Then test it by writing a program.

# Funkcja lambda zwraca True, jeśli liczba jest parzysta.
is_even = lambda number: number % 2 == 0

# Testujemy funkcję na kilku liczbach.
numbers = [2, 7, 10, 13]

for number in numbers:
    print(f"{number} is even: {is_even(number)}")
