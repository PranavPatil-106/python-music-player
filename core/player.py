from core.playlist import Playlist

class MusicPlayer:
    """ This controls the music player """

    def __init__ (self, playlist):
        """ Makes a new music player """

        # the playlist
        self.playlist= playlist

        # current song
        self.current= self.playlist.head

    def play (self):
        """ Plays the song """

        if self.current:
            print (f"Now Playing: {self.current.song.display()}")
        else:
            print ("No songs in the playlist")

    def next_song (self):
        """ Goes to next song """

        if self.current and self.current.next:
            self.current= self.current.next
            self.play()
        else:
            print("End of the playlist")
    
    def prev_song (self):
        """ Goes to previous song """

        if self.current and self.current.prev:
            self.current= self.current.prev
            self.play()
        else:
            print("Start of the playlist")
