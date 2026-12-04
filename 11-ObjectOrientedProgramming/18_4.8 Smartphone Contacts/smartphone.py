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


from contact import Contact  # Importujemy klasę opisującą pojedynczy kontakt.
from contact_list import Contact_List  # Importujemy klasę opisującą listę kontaktów.


def main():  # Definiujemy główną funkcję programu.
    contacts = Contact_List()  # Tworzymy obiekt przechowujący listę kontaktów.

    contacts.add_contact(Contact("John Brown", "brown@onet.pl", "555234000"))  # Tworzymy i dodajemy pierwszy kontakt.
    contacts.add_contact(Contact("Anna May", "am@o2.pl", "232000199"))  # Tworzymy i dodajemy drugi kontakt.
    contacts.add_contact(Contact("George Small", "smallg@google.pl", "222999100"))  # Tworzymy i dodajemy trzeci kontakt.
    contacts.add_contact(Contact("Paola Big", "bigpaola@poczta.pl", "100200300"))  # Tworzymy i dodajemy czwarty kontakt.

    contacts.show_contacts()  # Wyświetlamy wszystkie zapisane kontakty.


if __name__ == "__main__":  # Sprawdzamy, czy uruchomiono bezpośrednio ten plik.
    main()  # Uruchamiamy główną funkcję programu.