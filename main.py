from core.playlist import Playlist
from core.player import MusicPlayer

def show_menu():
    """ Shows the menu to user """

    print("\nMusic Player Menu")
    print("1. Add Song")
    print("2. Remove Song")
    print("3. Show Playlist")
    print("4. Play")
    print("5. Next Song")
    print("6. Previous Song")
    print("7. Shuffle Playlist")
    print("8. Exit")

if __name__ == "__main__":
    playlist= Playlist("My Playlist")
    player= MusicPlayer(playlist)

    while True:
        show_menu()
        choice= input("Enter Choice: ")

        if choice== "1":
            # adding new song
            title= input("Enter song title: ")
            song= playlist.add_song(title)

            # if its first song then set it as current
            if player.current is None:
                player.current = playlist.head
            print(f"Added : {song.display()}")

        elif choice== "2":
            # removing song
            song_id= int(input("Enter Song ID to remove: "))
            if playlist.remove_song(song_id):
                print("Song removed")
            else:
                print("Song not found")

        elif choice== "3":
            # showing all songs
            print ("Playlist:")
            for s in playlist.show_all():
                print(" -", s)

        elif choice== "4":
            # play the song
            player.play()

        elif choice== "5":
            # go to next song
            player.next_song()

        elif choice== "6":
            # go to previous song
            player.prev_song()

        elif choice== "7":
            # shuffle the songs
            playlist.shuffle_playlist()
            print("Shuffled Playlist:")
            for s in playlist.show_all():
                print(" -", s)

        elif choice== "8":
            # quit the program
            print("Exiting Music Player")
            break

        else:
            print("Invalid choice, try again")