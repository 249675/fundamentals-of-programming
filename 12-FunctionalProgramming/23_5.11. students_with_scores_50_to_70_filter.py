# Students obtained test results (in points, from 0 to 100).
# Write a program that displays students whose scores are between
# 50 and 70 points. Use an anonymous function and filter().

# Dane studentów: imię oraz wynik testu.
test_results = [
    {"name": "Peter", "result": 27},
    {"name": "Anna", "result": 63},
    {"name": "Robert", "result": 92},
    {"name": "Paul", "result": 46},
    {"name": "Barbara", "result": 52}
]

# filter() wybiera wyniki z przedziału od 50 do 70 punktów włącznie.
selected_students = list(filter(lambda student: 50 <= student["result"] <= 70,test_results))

for student in selected_students:
    print(f'{student["name"]}: {student["result"]}')
