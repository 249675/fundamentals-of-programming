# Write a program that calculates the average speed of a vehicle.
# Enter from the keyboard: a distance in km, a number of travel hours
# and a number of travel minutes. Define a function avg_speed(distance,
# hours, minutes) that returns the calculated average speed.

# Funkcja oblicza średnią prędkość: droga podzielona przez czas w godzinach.
def avg_speed(distance, hours, minutes):
    total_hours = hours + minutes / 60
    return distance / total_hours


# Pobieramy dane od użytkownika.
distance = float(input("Enter distance in km: "))
hours = int(input("Enter number of travel hours: "))
minutes = int(input("Enter number of travel minutes: "))

# Obliczamy średnią prędkość i wyświetlamy wynik.
result = avg_speed(distance, hours, minutes)
print(f"Average speed: {result:.1f} km/h")
