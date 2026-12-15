import tkinter as TK
from tkinter import ttk

root =  TK.Tk()

style = ttk.Style()
style.theme_use("vista") # use the default windows styles

button = ttk.Button(root, text="Hello, world")
button.pack(padx=20, pady=20)

root.mainloop()
