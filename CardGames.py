from tkinter import *
import pandas as pd
import os
from datetime import datetime

### Frames ###

window = Tk() # Parent window for whole game
window.title("Card Games")
# Open window at 1920x1080 (1080p) and center on screen
WIDTH, HEIGHT = 1920, 1080
window.geometry(f"{WIDTH}x{HEIGHT}")
window.minsize(1280, 720)
window.configure(bg="#6aa5f8")
window.update_idletasks()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
x = (screen_width // 2) - (WIDTH // 2)
y = (screen_height // 2) - (HEIGHT // 2)
window.geometry(f"{WIDTH}x{HEIGHT}+{x}+{y}")

# Configure grid on the root window so child frames can be centered with grid
window.grid_rowconfigure(0, weight=1)
window.grid_rowconfigure(1, weight=0)
window.grid_rowconfigure(2, weight=1)
window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=0)
window.grid_columnconfigure(2, weight=1)

def _tkinter_callback_exception(exc, val, tb):
    import traceback
    traceback.print_exception(exc, val, tb)

window.report_callback_exception = _tkinter_callback_exception

gameChoice = Frame(window, bg="#6aa5f8", bd=3, relief="ridge") 

import Components as comp

### Buttons, labels, and other widgets ###

backgroundLabel = Label(window, image=comp.backgroundImage)
backgroundLabel.place(x=0, y=0, relwidth=1, relheight=1)
backgroundLabel.lower()

gameChoiceLabel = Label(gameChoice, text = "Choose the game you would like to play:", font = ("Calibri", 20, "bold"), bg="#2596be", bd=3, relief="ridge")

confirmGameChoiceButton = Button(gameChoice, 
                                    text = "Choose a game", 
                                    fg = "grey", 
                                    state = "disabled", 
                                    command = lambda: startGame(game), 
                                    bg="#f45151", 
                                    bd=3, 
                                    relief="ridge")

heartsButton = Button(gameChoice, image = comp.heartsImage, command = lambda: confirm("Hearts"))
forecastButton = Button(gameChoice, image = comp.forecastImage, command = lambda: confirm("Forecast"))
soloButton = Button(gameChoice, image = comp.soloImage, command = lambda: confirm("Solo"))
barbuButton = Button(gameChoice, image = comp.barbuImage, command = lambda: confirm("Barbu"))
pokerButton = Button(gameChoice, image = comp.pokerImage, command = lambda: confirm("Poker"))

### Functions ###

def confirm(choice):
    global game
    game = choice
    confirmGameChoiceButton.config(text = game)
    confirmGameChoiceButton.config(state = "active")

def startGame(game):
    gameChoice.destroy()
    if (game == "Hearts"):
        hearts()
    elif (game == "Forecast"):
        forecast()
    elif (game == "Solo"):
        solo()
    elif (game == "Barbu"):
        import Barbu as barbu
        barbu.set_app(window, comp)
        barbu.barbuNameEntry()
    elif (game == "Poker"):
        poker()
    else:
        print("Error in startGame function") # Should never print

def chooseGame():
    ### Grid layout ###
    # Place the gameChoice frame centered in the window using the root grid
    gameChoice.grid(row=1, column=1)

    # Layout inside gameChoice using grid
    gameChoice.grid_rowconfigure(0, weight=0)
    gameChoice.grid_rowconfigure(1, weight=0)
    gameChoice.grid_rowconfigure(2, weight=0)
    gameChoice.grid_columnconfigure(0, weight=1)
    gameChoice.grid_columnconfigure(1, weight=1)
    gameChoice.grid_columnconfigure(2, weight=1)
    gameChoice.grid_columnconfigure(3, weight=1)
    gameChoice.grid_columnconfigure(4, weight=1)

    gameChoiceLabel.grid(row=0, column=0, columnspan=5, pady=(10,10))
    heartsButton.grid(row=1, column=0, padx=8, pady=10)
    forecastButton.grid(row=1, column=1, padx=8, pady=10)
    soloButton.grid(row=1, column=2, padx=8, pady=10)
    barbuButton.grid(row=1, column=3, padx=8, pady=10)
    pokerButton.grid(row=1, column=4, padx=8, pady=10)
    confirmGameChoiceButton.grid(row=2, column=0, columnspan=5, pady=(10,10))

def hearts():
    print("Have not yet written the code for hearts (:")

def forecast():
    print("Have not yet written the code for forecast (:")

def solo():
    print("Have not yet written the code for solo (:")

def poker():
    print("Have not yet written the code for poker (:")

chooseGame()

try:
    window.mainloop()
except KeyboardInterrupt:
    try:
        window.destroy()
    except Exception:
        pass