# Music Player

A simple music player built with Python that uses linked lists to manage playlists.

## Features

- Add songs to playlist
- Remove songs from playlist
- View all songs in playlist
- Play current song
- Navigate to next/previous song
- Shuffle playlist
- Exit program

## How to Run

1. Make sure you have Python installed
2. Open terminal/command prompt
3. Navigate to the project folder
4. Run the main file:
   ```
   python main.py
   ```

## Menu Options

1. **Add Song** - Add a new song to the playlist
2. **Remove Song** - Remove a song by its ID
3. **Show Playlist** - Display all songs in the playlist
4. **Play** - Play the current song
5. **Next Song** - Go to the next song
6. **Previous Song** - Go to the previous song
7. **Shuffle Playlist** - Randomly shuffle all songs
8. **Exit** - Quit the program

## Project Structure

```
Assignment/
├── main.py              # Main program file
├── core/
│   ├── playlist.py      # Playlist class
│   ├── player.py        # Music player class
│   ├── song.py          # Song class
│   └── node.py          # Node class for linked list
└── README.md           # This file
```

## How It Works

- Each song gets a unique ID automatically
- Songs are stored in a doubly linked list
- You can navigate forward and backward through songs
- Shuffle permanently reorders the playlist

## Example Usage

1. Start the program
2. Choose option 1 to add a song
3. Enter the song title
4. The song gets added with a unique ID
5. Use other options to manage your playlist

Enjoy your music!
