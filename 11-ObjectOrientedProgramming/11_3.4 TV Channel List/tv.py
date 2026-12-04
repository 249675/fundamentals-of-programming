#In the TV class, add the channels attribute containing a list of available TV channel names (use an array). Initially, the array should be empty (TV not programmed, no available channels). Add set_channels(channels_list) and show_channels() methods in the TV class, which allows you to set channels on the TV and print the list of available channels. Sample list of available channels:

#Channel list:
#1. TVP1
#2. TVP2
#3. Polsat
#4. TVN
#5. Filmbox
#6. Discovery
#Then, try using the TV set:

class TV:
    def __init__(self):
        self.is_on = False  # Telewizor zaczyna wyłączony.
        self.channel_no = 1  # Numer kanału liczymy od 1.
        self.channels = []  # Na początku telewizor nie ma zaprogramowanych stacji.
    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def set_channel(self, new_channel_no):
        self.channel_no = new_channel_no  # Zapisujemy wybrany kanał.

    def set_channels(self, channels_list):
        self.channels = channels_list  # Przypisujemy listę stacji do telewizora.

    def show_channels(self):
        print("Channel list:")
        # Numerujemy stacje tak jak na pilocie, od 1.
        number = 1
        for name in self.channels:
            print(f"{number}. {name}")
            number += 1

    def show_status(self):
        # Stan zasilania decyduje, które informacje wypiszemy.
        if self.is_on:
            print(f"TV is on, channel {self.channel_no}")
        else:
            print("TV is off")
