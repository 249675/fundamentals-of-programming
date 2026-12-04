#The medical thermometer measures the patient's temperature in the range from 34.0 to 42.0 degrees Celsius, with an accuracy of 0.1 degrees. 
# Write a program in which define a class that describes the states and behaviors of the thermometer. 
# The thermometer should enable temperature measurement (do it by generating a random number from the 34.0 to 42.0 range) 
# and display the measured value. If the temperature is at least 37 degrees Celsius, 
# the thermometer should additionally display the 'Fever' message, e.g.

#Temperature: 37.2C (fever)
#When the temperature is at least 41.0, the thermometer should additionally print the message 'CRITICAL TEMPERATURE!!'. 
# Place the class definition and the main program in separate files. Then use the program and:

#Create a thermometer
#Turn thermometer on
#Measure temperature
#Display temperature
#Turn thermometer off



import random  


class Thermometer:  # Tworzymy klasę opisującą termometr.

    def __init__(self):  # Konstruktor ustawiający początkowe wartości obiektu.
        self.is_on = False 
        self.temperature = None 

    def turn_on(self):  
        self.is_on = True  

    def turn_off(self):  
        self.is_on = False  

    def measure_temperature(self):  # Metoda wykonująca pomiar temperatury.
        if self.is_on:  # Sprawdzamy, czy termometr jest włączony.
            self.temperature = random.randint(340, 420) / 10  # Losujemy liczbę od 340 do 420 i dzielimy przez 10, uzyskując temperaturę od 34.0 do 42.0.

    def show_temperature(self):  # Metoda wyświetlająca zmierzoną temperaturę.
        if not self.is_on or self.temperature is None:  # Sprawdzamy, czy termometr jest wyłączony LUB nie wykonano jeszcze pomiaru.
            print("No temperature reading.")  # Wyświetlamy informację o braku pomiaru.
            return  # Kończymy działanie metody, nie wykonując dalszych instrukcji.

        message = f"Temperature: {self.temperature:.1f}C"  # Tworzymy napis z temperaturą z dokładnością do jednego miejsca po przecinku.
        if self.temperature >= 37:  # Sprawdzamy, czy temperatura wynosi co najmniej 37 stopni.
            message += " (fever)"  # Dopisujemy do komunikatu informację o gorączce.
        print(message)  # Wyświetlamy przygotowany komunikat.

        if self.temperature >= 41:  # Sprawdzamy, czy temperatura wynosi co najmniej 41 stopni.
            print("CRITICAL TEMPERATURE!!")  # Wyświetlamy dodatkowe ostrzeżenie o krytycznej temperaturze.