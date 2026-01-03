import customtkinter as ctk
from tkinter import filedialog

app = ctk.CTk()
app.geometry("256x256")

def optionmenu_callback(choice):
    print("optionmenu dropdown clicked:", choice)

optionmenu = ctk.CTkOptionMenu(app, values=["Video", "Steam Game"], command=optionmenu_callback)
lbl1 = ctk.CTkLabel(app, text="")
entry1 = ctk.CTkEntry(app)
lbl2 = ctk.CTkLabel(app, text="")
entry2 = ctk.CTkEntry(app)
filePicker = ctk.CTk

optionmenu.pack()
lbl1.pack()
entry1.pack()
lbl2.pack()
entry2.pack()

app.mainloop()