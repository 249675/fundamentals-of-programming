# The final grades obtained by students in the "Economic Geography" course
# are included in an array. Write a program that calculates the arithmetic
# mean of the grades, excluding negative grades (2.0). Use filter() with
# an anonymous function.

# Oceny z przykładu w teorii. Ocena 2.0 oznacza ocenę negatywną.
grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0]

# filter() usuwa oceny niedostateczne (2.0).
positive_grades = list(filter(lambda grade: grade > 2.0, grades))

# Obliczamy średnią z pozostałych ocen.
average = sum(positive_grades) / len(positive_grades)

print(f"Arithmetic mean for grades greater than 2.0 is {average:.2f}")
