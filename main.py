import audioplayer
import os
import tkinter as tk
from tkinter import filedialog
from tinytag import TinyTag
from time import sleep
from random import shuffle

def main():
    path = select_folder() #Browse File
    if path:
        file_list = os.listdir(path)
        for file in file_list:
            if ".mp3" not in file:
                file_list.remove(file)
        
        #Enlist Songs
        print("Songs Found: ")
        for song_num in range(len(file_list)):
            print(str(song_num + 1 ) + ". " +file_list[song_num])

        #Randomizes Songs
        shuffle(file_list)

        #Playing Songs
        for song in file_list:
            tag = TinyTag.get(path+"/"+song)
            wait = tag.duration
            if wait == None:
                wait = 0.0
            player = audioplayer.AudioPlayer(path+"/"+song)
            print(f"\n\n==========================\nNow Playing: {song}\n==========================")
            player.play(block=True)
                




def select_folder():
    root = tk.Tk()
    root.withdraw()  # Hide the main tkinter window

    folder_path = filedialog.askdirectory(
        title="Select a Folder",
        initialdir="/" # Optional: Set an initial directory
    )

    if folder_path:  # Check if a folder was selected (not canceled)
        print(f"Selected folder: {folder_path}")
    else:
        print("Folder selection canceled.")

    root.destroy() # Close the tkinter root window
    return folder_path






if __name__ == "__main__":
    main()
