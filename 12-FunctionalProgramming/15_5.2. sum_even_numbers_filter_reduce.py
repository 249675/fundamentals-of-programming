# Write a program that calculates the sum of even numbers.
# Use filter(), reduce() and anonymous functions.
# First, use filtering to extract even numbers. Then use reduce()
# to calculate the sum of those numbers.

from functools import reduce

# Lista liczb podana w zadaniu.
numbers = [2, 4, 6, 3, 7, 5]

# filter() wybiera liczby parzyste.
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))

# reduce() dodaje do siebie kolejne liczby z listy.
result = reduce(lambda x, y: x + y, even_numbers)
#Bierze dwie pierwsze liczby.
#Wykonuje na nich operację.
#Zapamiętuje wynik.
#Bierze wynik i kolejną liczbę.
#Powtarza, aż skończą się elementy.

print(f"Even numbers: {even_numbers}")
print(f"Sum of even numbers: {result}")
