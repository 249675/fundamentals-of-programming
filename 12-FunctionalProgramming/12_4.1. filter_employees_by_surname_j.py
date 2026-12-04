# Save the list of employees in a string array. Then, write a program
# that displays people whose surnames start with the letter 'J'.
# Use anonymous and filter() functions.

# Lista pracowników: nazwisko, a następnie imię.
employees = [
    "SMITH Lucy",
    "JONES Janet",
    "LEE Jerry",
    "JACKSON Peter",
    "JOHNSON Rick",
    "LEWIS Terry",
    "CLARKE Robin"
]

# filter() pozostawia osoby, których nazwisko (pierwszy znak tekstu) zaczyna się od J.
emp_J = list(filter(lambda employee: employee[0] == "J", employees))

for employee in emp_J:
    print(employee)
