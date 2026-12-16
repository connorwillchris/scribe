import tkinter as tk
from tkinter import ttk

class Settings(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        self.parent = parent

        tk.Label(
            self,
            text="Settings Screen"
        ).pack(pady=20)

        tk.Button(
            self,
            text="Back",
            command=self.parent.show_home
        ).pack()
