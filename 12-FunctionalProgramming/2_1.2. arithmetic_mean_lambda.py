# Define an anonymous (lambda) function that calculates the arithmetic mean
# of two numbers. Then, write a program that takes two integer numbers
# from the keyboard and calculates their arithmetic mean.

# Pobieramy dwie liczby całkowite z klawiatury.
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

# Funkcja lambda oblicza średnią arytmetyczną.
mean = lambda x, y: (x + y) / 2

# Obliczamy średnią i wyświetlamy wynik.
result = mean(n1, n2)
print(f"The arithmetic mean of the numbers {n1} and {n2} is {result}")
