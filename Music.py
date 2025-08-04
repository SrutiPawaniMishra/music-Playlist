Playlist = []

def add_song():
    song = input("Add your song").strip()
    Playlist.append(song)
    print(f"{song} added to the Playlist")

def remove_song():
    song = input("Remove the song you wanted")
    if song in Playlist:
        Playlist.remove(song).strip()
        print("The song was removed")
    else:
        print("The song is not found")

def view_playlist():
    if not Playlist:
        print("Playlist not found")
    else:
        print("-------Current Playlist-------")
        for i,song  in enumerate(Playlist):
            print(f"{i} {song}")
        print("-------------------------------")

def save_playlist():
    try:
        with open("Playlist.txt", 'w') as text:
            text.writelines(song + '\n' for song in Playlist)
        print(" Playlist saved successfully!")
    except FileNotFoundError:
        print("⚠️ File was not saved.")

def music():
    while True:
        print("Add Music Playlists")
        print("1. Add Your Song")
        print("2. Removed Your Song")
        print("3. View Your Playlist")
        print("4. Save Your Playlist")

        choice = input("Enter the Your choice from 1-4: ")

        if choice == "1":
            add_song()
        elif choice == "2":
            remove_song()
        elif choice == "3":
            view_playlist()
        elif choice == "4":
            save_playlist()
            print("This is Your Playlist...")
            break
        else:
            print("Error Occurred!!")


music()








