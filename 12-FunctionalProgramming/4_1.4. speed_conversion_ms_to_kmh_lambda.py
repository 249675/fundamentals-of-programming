# Write a program that converts speed in meters per second to speed
# in kilometers per hour. Define and use an anonymous function ms_to_kmh(ms).

# Funkcja lambda przelicza m/s na km/h.
ms_to_kmh = lambda ms: ms * 3.6

# Przykładowe prędkości podane w zadaniu.
speeds = [10, 35]

# Przeliczamy i wyświetlamy każdą prędkość.
for speed in speeds:
    print(f"{speed} m/s = {ms_to_kmh(speed)} km/h")
