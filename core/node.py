from core.song import Song

class SongNode:
    """ This is a node for the song """

    def __init__ (self, song):
        """ Makes a new node """
        
        self.song= song     # Stores song object

        # Pointers 
        self.prev= None
        self.next= None