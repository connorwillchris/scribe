import tkinter as tk
from tkinter import ttk

from home import Home
from settings import Settings

class Application(tk.Tk):

    def __init__(self):
        super().__init__()

        style = ttk.Style()
        print(style.theme_names())
        style.theme_use("clam")

        self.title("Scribe")
        self.geometry("500x300")

        self.home = Home(self)
        self.settings = Settings(self)

        self.show_home()

    def show_home(self):
        self.settings.pack_forget()
        self.home.pack(fill="both", expand=True)

    def show_settings(self):
        self.home.pack_forget()
        self.settings.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = Application()
    app.mainloop()
