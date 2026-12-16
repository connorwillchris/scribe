import tkinter as tk
from tkinter import ttk

class Home(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        self.parent = parent

        tk.Label(
            self,
            text="Home Screen"
        ).pack(pady=20)

        tk.Button(
            self,
            text="Settings",
            command=self.parent.show_settings
        ).pack()
