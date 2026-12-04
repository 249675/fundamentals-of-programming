#Write a program containing a Statistics class that describes the properties of any set of numbers. The class should allow to:

#Add to the set of numbers, the next number read from the keyboard (store the numbers in the array)
#Display all numbers separated by a space
#Determine the greatest number
#Determine the smallest number
#Calculate the arithmetic mean of numbers
#Calculate of the median
#Print of calculated / determined statistical quantities (minimum, maximum, arithmetic mean, median)
#Then, use the program for numbers below to calculate and print the basic staticstics:

#12, 37, 6, 9, 17 

class Statistics:  

    def __init__(self):
        self.numbers = []  # Tworzymy pustą listę, w której będziemy przechowywać liczby.

    def add_number(self):  # Metoda dodająca nową liczbę do listy.
        number = float(input("Enter a number: "))  # Pobieramy liczbę od użytkownika i zamieniamy ją na typ float.
        self.numbers.append(number)  # Dodajemy pobraną liczbę na koniec listy.

    def show_numbers(self):  
        for number in self.numbers:  # Pobieramy kolejno każdą liczbę z listy.
            print(number, end=" ")  # Wyświetlamy liczbę i spację zamiast przejścia do nowej linii.
        print()  # Przechodzimy do nowej linii po zakończeniu pętli.

    def maximum(self):  # Metoda zwracająca największą liczbę.
        return max(self.numbers)  # Zwracamy największą wartość z listy.

    def minimum(self):  # Metoda zwracająca najmniejszą liczbę.
        return min(self.numbers)  # Zwracamy najmniejszą wartość z listy.

    def mean(self):  # Metoda obliczająca średnią arytmetyczną.
        return sum(self.numbers) / len(self.numbers)  # Dzielimy sumę wszystkich liczb przez ich ilość.

    def median(self):  # Metoda obliczająca medianę.
        ordered = sorted(self.numbers)  # Tworzymy nową listę posortowaną rosnąco.
        count = len(ordered)  # Zapisujemy liczbę elementów posortowanej listy.
        middle = count // 2  # Dzielimy liczbę elementów przez 2 bez reszty, aby wyznaczyć środkowy indeks.
        if count % 2 == 1:  # Sprawdzamy, czy liczba elementów jest nieparzysta.
            return ordered[middle]  # Zwracamy wartość znajdującą się na środku listy.
        return (ordered[middle - 1] + ordered[middle]) / 2  # Dla parzystej liczby elementów zwracamy średnią dwóch środkowych liczb.

    def show_statistics(self):  # Metoda wyświetlająca wszystkie obliczone statystyki.
        if not self.numbers:  # Sprawdzamy, czy lista jest pusta.
            print("No numbers entered.")  # Wyświetlamy informację o braku liczb.
            return  # Kończymy działanie metody, aby uniknąć błędów obliczeniowych.

        print(f"Minimum: {self.minimum():g}")  # Wyświetlamy najmniejszą liczbę.
        print(f"Maximum: {self.maximum():g}")  # Wyświetlamy największą liczbę.
        print(f"Mean: {self.mean():g}")  # Wyświetlamy średnią arytmetyczną.
        print(f"Median: {self.median():g}")  # Wyświetlamy medianę.


stats = Statistics()  # Tworzymy obiekt klasy Statistics.

for _ in range(5):  # Wykonujemy pętlę dokładnie 5 razy.
    stats.add_number()  # Przy każdym powtórzeniu pobieramy jedną liczbę od użytkownika.

stats.show_numbers()  # Wyświetlamy wszystkie wprowadzone liczby.
