# In a beverage factory, a machine fills 500 ml bottles.
# The allowable tolerance is 2%. Given the following ten filling values:
# 508, 500, 512, 499, 492, 511, 503, 476, 501, 509
# Calculate the percentage of incorrectly filled bottles.
# Use filter() along with a higher order function.

# Pojemność nominalna butelki i dopuszczalna tolerancja.
capacity = 500
tolerance = 0.02

# Wyniki pomiaru napełnienia dziesięciu butelek.
filled_bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]

# Obliczamy dolną i górną granicę prawidłowego napełnienia.
minimum = capacity * (1 - tolerance)
maximum = capacity * (1 + tolerance)

# Funkcja wyższego rzędu zwraca funkcję sprawdzającą, czy butelka
# mieści się w dopuszczalnym zakresie.
def is_correct_fill(minimum, maximum):
    return lambda amount: minimum <= amount <= maximum


# filter() wybiera butelki nieprawidłowo napełnione.
incorrect = list(filter(lambda amount: not is_correct_fill(minimum, maximum)(amount), filled_bottles))

# Obliczamy procent nieprawidłowo napełnionych butelek.
percentage = len(incorrect) / len(filled_bottles) * 100

print(f"Bottle capacity:    {capacity}ml")
print(f"Filling tolerance:  {tolerance * 100:.0f}%")

print("Filled bottles:     ", end="")
for bottle in filled_bottles:
    print(bottle, end=" ")

print()

print(f"Incorrectly filled: {percentage:.0f}%")