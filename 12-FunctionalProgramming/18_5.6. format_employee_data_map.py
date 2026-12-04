# The array contains employee data as (last name, first name) tuples.
# Write a program that displays employees whose last names are given
# in capital letters followed by first names, separated by commas.

# Dane pracowników zapisane jako krotki (nazwisko, imię).
employees = [
    ("Smith", "Lucy"),
    ("Jones", "Janet"),
    ("Lee", "Jerry"),
    ("Jackson", "Peter"),
    ("Johnson", "Rick"),
    ("Lewis", "Terry"),
    ("Clarke", "Robin")
]

# map() zamienia nazwisko na wielkie litery i łączy je z imieniem.
formatted_employees = list(map(lambda employee: employee[0].upper() + ", " + employee[1], employees))

for employee in formatted_employees:
    print(employee)
