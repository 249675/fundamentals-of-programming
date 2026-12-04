# A speed camera records vehicle speeds. The maximum permitted speed
# is 50 km/h. Write a program that displays speed values higher than
# the allowed speed. Use anonymous and filter() functions.

# Prędkości zarejestrowane przez fotoradar.
speeds = [48, 47, 54, 50, 42, 68, 39, 46]
allowed_speed = 50

# filter() wybiera tylko prędkości większe niż dozwolona.
too_fast = list(filter(lambda speed: speed > allowed_speed, speeds))

print(f"Recorded values: {speeds}")
print(f"Speed too high: {too_fast}")