#The Contact class contains the name, email and telephone fields enabling the description of a single contact on a smartphone.
#  The Contact_List class allows you to store contacts (store objects describing contacts in an array) and perform the following operations:

#Add a new contact
#Display the contact list
#Write a program consisting of 3 files (smartphone.py, contact.py, contact_list.py). In the mail program (smartphone.py), 
# create an object representing a contact list and add the following people data:

#John Brown     brown@onet.pl       555234000
#Anna May   	   am@o2.pl            232000199
#George Small   smallg@google.pl    222999100
#Paola Big      bigpaola@poczta.pl  100200300
#Then, display the contact list available on the smartphone.


class Contact_List:  # Tworzymy klasę opisującą listę kontaktów.

    def __init__(self):  # Konstruktor ustawiający początkowe wartości obiektu.
        self.contacts = []  # Tworzymy pustą listę przechowującą obiekty klasy Contact.

    def add_contact(self, contact):  # Metoda przyjmująca nowy kontakt jako argument.
        self.contacts.append(contact)  # Dodajemy otrzymany obiekt kontaktu na koniec listy.

    def show_contacts(self):  # Metoda wyświetlająca wszystkie zapisane kontakty.
        for contact in self.contacts:  # Pobieramy kolejno każdy obiekt kontaktu z listy.
            print(f"{contact.name:<14} {contact.email:<20} {contact.telephone}")  # Wyświetlamy imię i nazwisko, e-mail oraz numer telefonu w kolumnach.