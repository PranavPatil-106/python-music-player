class Song:
    """ This is a song class """

    id_counter = 1

    def __init__ (self, title):
        """ Makes a new song """

        # Assign unique ID
        self.id= Song.id_counter
        Song.id_counter += 1

        self.title= title

    def display(self):
        """ Shows the song info """

        return f"{self.title} (ID : {self.id})"