import os, sys
import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog

app = ctk.CTk()
app.geometry("512x256")

def close():
    sys.exit()

USER = os.environ["USER"]


def optMenu(choice):
    if choice == "Video":
        lbl.pack_forget()
        entry.pack_forget()
        instructions.pack_forget()
        filePicker.pack()
    elif choice == "Steam Game":
        lbl.pack()
        entry.pack()
        instructions.pack()
        filePicker.pack_forget()
    print("optionmenu dropdown clicked:", choice)

def pickFile():
    fp = filedialog.askopenfilename(initialdir=f"/home/{USER}", title="Select a video file", filetypes=(("Video Files", "*.mp4 *.wav *.mov"), ("All Files", "*.*")))

    if fp:
        filePicker.configure(text=fp)

optionmenu = ctk.CTkOptionMenu(app, values=["Video", "Steam Game"], command=optMenu)
lbl = ctk.CTkLabel(app, text="Input Steam ID:")
entry = ctk.CTkEntry(app)
filePicker = ctk.CTkButton(app, text="Select File", command=pickFile)
instructions = ctk.CTkLabel(app, text="You can find a game's id by looking for the numbers before the game's name in the store page.")

optionmenu.pack()

try:
    dir = f"/run/media/{USER}/{next(os.scandir(f"/run/media/{USER}")).name}"
except:
    topLevel = ctk.CTkToplevel()
    topLevel.geometry("256x128")
    warnLabel = ctk.CTkLabel(topLevel, text="You have no valid device!")
    exitBtn = ctk.CTkButton(topLevel, text="Exit", command=close)
    warnLabel.pack()
    exitBtn.pack()

app.mainloop()