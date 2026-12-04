# The data below contains a list of products available in stock and their
# unit price. Write a program that calculates the total value of products
# in stock. Use map(), sum() and an anonymous function.

# Każda krotka zawiera: (liczba sztuk, cena jednej sztuki).
stock = [(20, 5.50), (15, 8.30), (37, 3.85), (4, 11.60)]

# map() oblicza wartość każdego rodzaju produktu (ilość * cena).
values = list(map(lambda item: item[0] * item[1], stock))

# sum() dodaje wartości wszystkich produktów.
total = sum(values)

print(f"Products in stock: {stock}")
print(f"Total value: {total:.2f}")
