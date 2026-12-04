# Define a function that calculates the arithmetic mean of two numbers.
# Then, write a program that takes two integer numbers from the keyboard
# and calculates their arithmetic mean.

# Funkcja oblicza średnią arytmetyczną dwóch liczb.
def www(x, y):
    return (x + y) / 2


# Pobieramy dwie liczby całkowite z klawiatury.
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

# Obliczamy średnią i wyświetlamy wynik.
result = www(n1, n2)
print(f"The arithmetic mean of the numbers {n1} and {n2} is {result}")
