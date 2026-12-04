#Create a class that represents pieces of music. Define a class constructor that allows you to set the initial values of the 
# music piece (artist, track title, album, year) when the object is created. Complete the class with the __str__ method 
# returning the song data as a string, in the format as below (4 lines). Then, create two objects that represent two pieces 
# of music and print their data. Sample result:

class Song:  # Klasa Song opisuje jeden utwór muzyczny.
    def __init__(self, performer, title, album, year):  # Przy tworzeniu utworu Python przekazuje tu jego dane. self oznacza ten utwór.
        self.performer = performer  # Zapisujemy wykonawcę w obiekcie, np. "Ed Sheeran".
        self.title = title  # Zapisujemy tytuł utworu.
        self.album = album  # Zapisujemy nazwę albumu.
        self.year = year  # Zapisujemy rok wydania.

    def __str__(self):  # Ta specjalna metoda określa, jaki tekst zobaczymy po wywołaniu print(song1) lub print(song2).
        return (  # Zwracamy jeden tekst. Nawiasy pozwalają rozłożyć jego zapis na kilka linii kodu.
            f"Performer: {self.performer}\n"  # Wstawiamy wykonawcę. Znak \n przenosi dalszy tekst do nowego wiersza.
            f"Title:     {self.title}\n"  # Wstawiamy tytuł. Spacje po dwukropku wyrównują dane w pionie.
            f"Album:     {self.album}\n"  # Wstawiamy nazwę albumu i przechodzimy do nowego wiersza.
            f"Year:      {self.year}"  # Wstawiamy rok wydania. To ostatni wiersz opisu.
        )  # Python łączy powyższe cztery fragmenty w jeden tekst.


song1 = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)  # Tworzymy pierwszy utwór. Kolejność danych odpowiada parametrom w __init__.
song2 = Song("Queen", "Bohemian Rhapsody", "A Night at the Opera", 1975)  # Tworzymy drugi utwór z własnym wykonawcą, tytułem, albumem i rokiem.

print(song1)  # Python wywołuje __str__ dla song1 i wyświetla zwrócony opis utworu Eda Sheerana.
print()  # Wyświetlamy pustą linię między opisami.
print(song2)  # Python wywołuje tę samą metodę dla song2. Tym razem self oznacza utwór zespołu Queen.