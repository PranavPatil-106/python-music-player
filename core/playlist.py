import random
from core.song import Song
from core.node import SongNode

class Playlist:
    """ This is playlist class """

    def __init__ (self, name):
        """ Makes a new playlist """

        self.name= name     # name of playlist
        self.head= None     # first song
        self.tail= None     # last song

    def add_song (self, title):
        """ Adds song to playlist """

        song= Song(title)           # make new song object
        node= SongNode(song)        # put song in node

        if not self.head:
            self.head= self.tail= node
        else:
            self.tail.next= node
            node.prev= self.tail
            self.tail= node

        return song

    def remove_song (self, song_id):
        """ Removes song by id """

        current= self.head
        while current:
            if current.song.id== song_id:
                # Update previous node's next pointer
                if current.prev:
                    current.prev.next= current.next
                else:
                    self.head= current.next

                # Update next node's prev pointer
                if current.next:
                    current.next.prev= current.prev
                else:
                    self.tail= current.prev

                return True
            current= current.next
        return False
    
    def show_all(self):
        """ Shows all songs """

        titles = []
        current= self.head
        while current:
            titles.append(current.song.title)
            current= current.next
        return titles
    
    def shuffle_playlist(self):
        """ Shuffles the songs randomly """

        # Collects all nodes into list
        nodes = []
        current = self.head
        while current:
            nodes.append(current)
            current = current.next

        if not nodes:
            return

        # Shuffle them
        n = len(nodes)
        for i in range(n - 1, 0, -1):
            j = random.randint(0, i)
            nodes[i], nodes[j] = nodes[j], nodes[i]

        # put them back
        self.head = nodes[0]
        self.head.prev = None
        for i in range(1, n):
            nodes[i].prev = nodes[i - 1]
            nodes[i - 1].next = nodes[i]
        self.tail = nodes[-1]
        self.tail.next = None
