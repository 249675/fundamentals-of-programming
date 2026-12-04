# The educational course finished with a test. Display student scores
# equal to or greater than the minimum number of points: 70, 40 and 30.
# Use filter() and the following higher order function:
# def min_pts(limit):
#     return lambda pts: pts >= limit

# Wyniki uzyskane przez studentów.
results = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]

# Funkcja zwraca inną funkcję sprawdzającą minimalną liczbę punktów.
def min_pts(limit):
    return lambda pts: pts >= limit


# Dla każdego progu wybieramy wyniki, które są mu równe lub wyższe.
for limit in [70, 40, 30]:
    passed = list(filter(min_pts(limit), results))
    print(f"Min {limit} pts: {passed}")
