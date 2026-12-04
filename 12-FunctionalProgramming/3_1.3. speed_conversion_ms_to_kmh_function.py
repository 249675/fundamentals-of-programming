# Write a program that converts speed in meters per second to speed
# in kilometers per hour. Define a function ms_to_kmh(ms) that returns
# the calculated speed in km/h.

# Funkcja przelicza metry na sekundę na kilometry na godzinę.
def ms_to_kmh(ms):
    return ms * 3.6


# Przykładowe prędkości podane w zadaniu.
speeds = [10, 35]

# Przeliczamy i wyświetlamy każdą prędkość.
for speed in speeds:
    print(f"{speed} m/s = {ms_to_kmh(speed)} km/h")
