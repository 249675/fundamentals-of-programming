# The report below shows the last five credit card payments in Euro.
# Write a program that calculates and displays transaction amounts
# in Polish zlotys (1 EUR = 4.5 PLN). Use anonymous and map() functions.

# Kwoty transakcji w euro.
transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]

# map() przelicza każdą kwotę z EUR na PLN; round() zaokrągla do 2 miejsc.
transactions_in_pln = list(map(lambda amount: round(amount * 4.5, 2), transactions_in_eur))

# Wyświetlamy kwoty w złotówkach.
for amount in transactions_in_pln:
    print(f"{amount:.2f}")