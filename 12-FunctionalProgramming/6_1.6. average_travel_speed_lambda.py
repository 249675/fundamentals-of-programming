# Write a program that calculates the average speed of a vehicle.
# Enter from the keyboard: a distance in km, a number of travel hours
# and a number of travel minutes. Define and use an anonymous function
# avg_speed(distance, hours, minutes) to calculate the result.

# Pobieramy dane od użytkownika.
distance = float(input("Enter distance in km: "))
hours = int(input("Enter number of travel hours: "))
minutes = int(input("Enter number of travel minutes: "))

# Funkcja lambda przelicza czas na godziny i oblicza średnią prędkość.
avg_speed = lambda distance, hours, minutes: distance / (hours + minutes / 60)

# Obliczamy i wyświetlamy wynik.
result = avg_speed(distance, hours, minutes)
print(f"Average speed: {result:.1f} km/h")
