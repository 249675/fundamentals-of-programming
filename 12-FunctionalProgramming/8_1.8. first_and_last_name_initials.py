# Define an anonymous function initials(name, surname) that returns
# the first letters of the name and surname.

# Funkcja lambda zwraca pierwszą literę imienia i nazwiska.
initials = lambda name, surname: name[0] + surname[0]

# Przykładowe użycie funkcji.
name = "John"
surname = "Smith"

print(f"Initials: {initials(name, surname)}")
