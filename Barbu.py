from logging import root
from tkinter import Tk, ttk, Entry
import tkinter as tk

root = tk.Tk()
root.title("Barbu")

class Player1:
    name = ""
    index = 0
    score = 0
    remainingRounds = [["Trumps", "T"], ["No Last 2", "2"], ["No Hearts", "H"], ["Misére", "M"], ["No Queens", "Q"], ["No King of Hearts", "K"]]
    neccessaryDoubles = [0, 2, 2, 2]
    doubles = []
    pass
class Player2:
    name = ""
    index = 1
    score = 0
    remainingRounds = [["Trumps (T)", "T"], ["No Last 2 (2)", "2"], ["No Hearts (H)", "H"], ["Least Tricks - Misére (M)", "M"], ["No Queens (Q)", "Q"], ["No King of Hearts (K)", "K"]]
    neccessaryDoubles = [2, 0, 2, 2]
    doubles = []
    pass
class Player3:
    name = ""
    index = 2
    score = 0
    remainingRounds = [["Trumps (T)", "T"], ["No Last 2 (2)", "2"], ["No Hearts (H)", "H"], ["Least Tricks - Misére (M)", "M"], ["No Queens (Q)", "Q"], ["No King of Hearts (K)", "K"]]
    neccessaryDoubles = [2, 2, 0, 2]
    doubles = []
    pass
class Player4:
    name = ""
    index = 3
    score = 0
    remainingRounds = [["Trumps (T)", "T"], ["No Last 2 (2)", "2"], ["No Hearts (H)", "H"], ["Least Tricks - Misére (M)", "M"], ["No Queens (Q)", "Q"], ["No King of Hearts (K)", "K"]]
    neccessaryDoubles = [2, 2, 2, 0]
    doubles = []
    pass

def accept_names():
    
    Player1.name = p1Name.get()
    Player2.name = p2Name.get()
    Player3.name = p3Name.get()
    Player4.name = p4Name.get()

    namesInput.destroy()

# def accept_round_choice():
#     global choice
#     choice = roundChoice.get()
#     roundInput.destroy()

while Player1.name == "" or Player2.name == "" or Player3.name == "" or Player4.name == "" or Player1.name == Player2.name or Player1.name == Player3.name or Player1.name == Player4.name or Player2.name == Player3.name or Player2.name == Player4.name or Player3.name == Player4.name:
    namesInput = tk.Toplevel(root)
    namesInput.title("Barbu Player Names")

    frm = ttk.Frame(namesInput, padding=10)
    frm.grid()

    ttk.Label(
        frm,
        text="Welcome to Barbu! Please input the names of the players."
    ).grid(column=0, row=0, columnspan=4)

    p1Name = Entry(frm)
    p1Name.grid(column=0, row=1)

    p2Name = Entry(frm)
    p2Name.grid(column=1, row=1)

    p3Name = Entry(frm)
    p3Name.grid(column=2, row=1)

    p4Name = Entry(frm)
    p4Name.grid(column=3, row=1)

    ttk.Button(
        frm,
        text="Accept names",
        command=accept_names
    ).grid(column=0, row=2, columnspan=4)

    namesInput.mainloop()

def createScoreboard(root, players):
    global frame
    frame = ttk.Frame(root, padding=10)
    frame.pack(fill="x")
    for i, player in enumerate(players):
        playerLabel = ttk.Label(
            frame,
            text=player.name,
            font=("Helvetica", 16, "bold"),
            width=18,
            anchor="center"
        )
        scoreLabel = ttk.Label(
            frame,
            text=f"Score: {player.score}",
            font=("Helvetica", 14, "bold"),
            width=18,
            anchor="center"
        )
        playerLabel.grid(row=0, column=i, padx=10)
        scoreLabel.grid(row=1, column=i, padx=10)
        playerLabels.append(playerLabel)
        scoreLabels.append(scoreLabel)
    
def updateScores():
    for label, player in zip(scoreLabels, players):
        label.config(
            text=f"Score: {player.score}"
        )

def updateBarbu(barbuIndex):
    for i, (label, player) in enumerate(zip(playerLabels, players)):
        label.config(
            text=player.name,
            foreground="red" if i == barbuIndex else "black"
        )

def showRoundButtons(barbu):
    # hideAll()
    count = 0
    for label, code in barbu.remainingRounds:
        btn = ttk.Button(
            frame,
            text=label,
            command=lambda roundType=code: roundSelected(roundType, barbu),
            width=18
        )
        btn.grid(row=2, column=count, padx=5)
        count += 1
        roundButtons.append(btn)

def hideRoundButtons():
    for btn in roundButtons:
        btn.destroy()
    roundButtons.clear()

def double(doubler, doublee, barbu, roundChoice):
    if doublee.name not in doubler.doubles:
        doubler.doubles.append(doublee.name)
    else:
        doubler.doubles.remove(doublee.name)
    showDoubleButtons(doubler, barbu, roundChoice)

def showDoubleButtons(doubler, barbu, roundChoice):
    hideRoundButtons()
    hideDoubleButtons()
    doublees = players.copy()
    doublees.remove(doubler)
    for doublee in doublees:
        btn = tk.Button(
            frame,
            text=f"Double {doublee.name}",
            foreground="red" if doublee.name in doubler.doubles else "black",
            command=lambda doubler=doubler, doublee=doublee: double(doubler, doublee, barbu, roundChoice),
            width=18
        )
        btn.grid(row=2, column=doublee.index, padx=5)
        doubleButtons.append(btn)
    btn = tk.Button(
        frame,
        text="Confirm Doubles",
        command=lambda: nextDouble(doubler, barbu, roundChoice),
        width=18
    )
    btn.grid(row=2, column=doubler.index, padx=5)
    doubleButtons.append(btn)

def hideDoubleButtons():
    for btn in doubleButtons:
        btn.destroy()
    doubleButtons.clear()

def showScoreInput(roundChoice, barbu):
    hideAll()

    # Title
    title = tk.Label(
        frame,
        text=f"Enter scores for round {currentRoundIndex + 1}",
        font=("Arial", 14, "bold")
    )
    title.grid(row=2, column=0, columnspan=4, pady=10)

    entries = []

    # Player rows
    for i, p in enumerate(players):
        tk.Label(
            frame,
            text=p.name,
            width=15,
            anchor="w" # Align left
        ).grid(row=3, column=i, padx=5, pady=3, sticky="w")

        e = tk.Entry(frame, width=6)
        e.grid(row=4, column=i, padx=5, pady=3)
        entries.append(e)

    # Accept button
    acceptButton = tk.Button(
        frame,
        text="Accept scores",
        command=lambda: acceptScores(entries, roundChoice, barbu)
    )
    acceptButton.grid(
        row=len(players) + 1,
        column=0,
        columnspan=2,
        pady=15
    )
    # entries.append(acceptButton)

def acceptScores(roundScores, roundChoice, barbu):
    if roundChoice == "T":
        maxScore = 65
    elif roundChoice == "2":
        maxScore = -30
    elif roundChoice == "H":
        maxScore = -30
    elif roundChoice == "M":
        maxScore = -26
    elif roundChoice == "Q":
        maxScore = -24
    elif roundChoice == "K":
        maxScore = -20
    if roundScores.sum() != maxScore:
        showScoreInput(roundChoice, barbu)
    else:
        doubleCalculation(roundScores, barbu)

def hideScoreInput():
    for entry in entries:
        entry.destroy()
    entries.clear()
      
def hideAll():
    hideRoundButtons()
    hideDoubleButtons()
    hideScoreInput()

players = [Player1, Player2, Player3, Player4]
playerLabels = []

scores = [Player1.score, Player2.score, Player3.score, Player4.score]
scoreLabels = []

roundButtons = []
doubleButtons = []
entries = []

createScoreboard(root, players)
root.mainloop()

global barbuIndex
barbuIndex = 0
global currentRoundIndex
currentRoundIndex = 0

def startNextBarbu():
    if barbuIndex >= len(players):
        endGame()
        return

    currentRoundIndex = 0
    global barbu
    barbu = players[barbuIndex]

    print(f"\n{barbu.name} is the Barbu!")
    updateBarbu(barbuIndex) # Highlight current Barbu

    startNextRound()

def startNextRound():
    global currentRoundIndex
    currentRoundIndex += 1
    if currentRoundIndex > 6:
        advancePlayer()
        return

    print(f"Round {currentRoundIndex} of {barbu.name} being Barbu.")
    print("Remaining options:")

    for label, _ in barbu.remainingRounds:
        print(label)
    showRoundButtons(barbu)

def roundSelected(roundChoice, barbu):
    # Remove selected round
    for i, (_, code) in enumerate(barbu.remainingRounds):
        if code == roundChoice:
            del barbu.remainingRounds[i]
            break
    firstDoubler = players[(barbuIndex + 1) % 4]
    showDoubleButtons(firstDoubler, barbu, roundChoice)
    
# def doublePromptOld(player, round):
#     barbuIndex = players.index(player)
#     double = [[], [], [], []]
#     for i in range (1, 4):
#         currentPlayer = players[(players.index(player) + i) % 4]
#         possibleDoubles = players.copy()
#         possibleDoubles.remove(currentPlayer)
#         if round == 4:
#             if player.neccessaryDoubles[(i + barbuIndex) % 4] == 2:
#                 print(players[(players.index(player) + i) % 4].name + " must double " + player.name + " for the next 2 rounds!")
#                 double[(i + barbuIndex) % 4].append(player.name)
#                 possibleDoubles.remove(player)
#         elif round == 5:
#             if player.neccessaryDoubles[(i + barbuIndex) % 4] == 1:
#                 print(players[(players.index(player) + i) % 4].name + " must double " + player.name + " for this round!")
#                 double[(i + barbuIndex) % 4].append(player.name)
#                 possibleDoubles.remove(player)
#         possibleDoublesNames = ", ".join([possibleDoubles[j].name for j in range (len(possibleDoubles))])
#         doubleInput = checkForCorrectInput("Who will " + currentPlayer.name + " double? (" + possibleDoublesNames + ", none for no doubles, max to double everyone): ", [possibleDoubles[j].name for j in range (len(possibleDoubles))] + ["none", "max"])
#         if doubleInput == "max":
#             for possibleDouble in possibleDoubles:
#                 double[(i + barbuIndex) % 4].append(possibleDouble.name)
#         elif doubleInput == "none":
#             pass
#         else:
#             for k in range (len(possibleDoubles)):
#                 if doubleInput == possibleDoubles[k].name:
#                     double[(i + barbuIndex) % 4].append(doubleInput)
#                     possibleDoubles.remove(possibleDoubles[k])
#                     break
#             possibleDoublesNames = ", ".join([possibleDoubles[j].name for j in range (len(possibleDoubles))])
#             doubleInput = checkForCorrectInput("Would " + currentPlayer.name + " like to double anyone else? (" + possibleDoublesNames + ", no to stop doubling, max to double everyone): ", [possibleDoubles[j].name for j in range(len(possibleDoubles))] + ["no", "max"])
#             if doubleInput == "no":
#                 pass
#             elif doubleInput == "max":
#                 for possibleDouble in possibleDoubles:
#                     double[(i + barbuIndex) % 4].append(possibleDouble.name)
#             else:
#                 double[(i + barbuIndex) % 4].append(doubleInput)
#     for i in range (1, 4):
#         if player.name in double[(i + barbuIndex) % 4]:
#             if player.neccessaryDoubles[(i + barbuIndex) % 4] > 0:
#                 player.neccessaryDoubles[(i + barbuIndex) % 4] -= 1
#     # Barbu's chance to redouble
#     possibleRedoubles = players.copy()
#     possibleRedoubles.remove(player)
#     for i in range (1, 4):
#         if player.name not in double[(i + barbuIndex) % 4]:
#             possibleRedoubles.remove(players[(players.index(player) + i) % 4])
#     if len(possibleRedoubles) > 1:
#         possibleRedoublesNames = ", ".join([possibleRedoubles[j].name for j in range (len(possibleRedoubles))])
#         redoubleInput = checkForCorrectInput("Would " + player.name + " like to redouble anyone? (" + possibleRedoublesNames + ", no for no redoubles, max to redouble everyone): ", [possibleRedoubles[j].name for j in range (len(possibleRedoubles))] + ["no", "max"])
#         if redoubleInput == "max":
#             for possibleRedouble in possibleRedoubles:
#                 double[barbuIndex].append(possibleRedouble.name)
#         elif redoubleInput == "no":
#             pass
#         else:
#             for k in range (len(possibleRedoubles)):
#                 if redoubleInput == possibleRedoubles[k].name:
#                     double[barbuIndex].append(redoubleInput)
#                     possibleRedoubles.remove(possibleRedoubles[k])
#                     break
#             possibleRedoublesNames = ", ".join([possibleRedoubles[j].name for j in range (len(possibleRedoubles))])
#             redoubleInput = checkForCorrectInput("Would " + player.name + " like to redouble anyone else? (" + possibleRedoublesNames + ", no to stop redoubling, max to redouble everyone): ", [possibleRedoubles[j].name for j in range(len(possibleRedoubles))] + ["no", "max"])
#             if redoubleInput == "no":
#                 pass
#             elif redoubleInput == "max":
#                 for possibleRedouble in possibleRedoubles:
#                     double[barbuIndex].append(possibleRedouble.name)
#             else:
#                 double[barbuIndex].append(redoubleInput)
#                 pass
#     elif len(possibleRedoubles) == 1:
#         redoubleInput = checkForCorrectInput("Would " + player.name + " like to redouble " + possibleRedoubles[0].name + "? (y/n): ", ["y", "n"])
#         if redoubleInput == "y":
#             double[barbuIndex].append(possibleRedoubles[0].name)
#     else:
#         print("No one to redouble.")
#     print("Doubles this round: " + "\n")
#     for i in range (1, 4):
#         if len(double[(i + barbuIndex) % 4]) > 0:
#             print(players[(i + barbuIndex) % 4].name + " has doubled: " + ", ".join(double[(i + barbuIndex) % 4]))
#         else:
#             print(players[(i + barbuIndex) % 4].name + " has not doubled anyone.")
#     if len(double[barbuIndex]) > 0:
#         print(player.name + " has redoubled: " + ", ".join(double[barbuIndex]))
#     else:
#         print(player.name + " has not redoubled anyone.")
#     checkDoubles = checkForCorrectInput("Are the doubles correct? [y/n]: ", ["y", "n"])
#     while checkDoubles != "y":
#         double = doublePrompt(player) # Fix this later, want it to ask who's doubles are wrong specifically
#         checkDoubles = checkForCorrectInput("Are the doubles correct? [y/n]: ", ["y", "n"])
#     return double

def nextDouble(currentDoubler, barbu, roundChoice):
    doublerIndex = players.index(currentDoubler)
    if doublerIndex == barbuIndex % 4:
        # All done doubling
        showScoreInput(roundChoice, barbu)
    else:
        nextDoubler = players[(doublerIndex + 1) % 4]
        showDoubleButtons(nextDoubler, barbu, roundChoice)

def doubleCalculation(roundScores):
    roundScoresCopy = roundScores.copy()
    for playerIndex in range (4):
        currentPlayer = players[playerIndex]
        if players[(playerIndex + 1) % 4].name in currentPlayer.doubles:
            roundScores[playerIndex] += roundScoresCopy[playerIndex] - roundScoresCopy[(playerIndex + 1) % 4]
            roundScores[(playerIndex + 1) % 4] -= roundScoresCopy[playerIndex] - roundScoresCopy[(playerIndex + 1) % 4]
        if players[(playerIndex + 2) % 4].name in currentPlayer.doubles:
            roundScores[playerIndex] += roundScoresCopy[playerIndex] - roundScoresCopy[(playerIndex + 2) % 4]
            roundScores[(playerIndex + 2) % 4] -= roundScoresCopy[playerIndex] - roundScoresCopy[(playerIndex + 2) % 4]
        if players[(playerIndex + 3) % 4].name in currentPlayer.doubles:
            roundScores[playerIndex] += roundScoresCopy[playerIndex] - roundScoresCopy[(playerIndex + 3) % 4]
            roundScores[(playerIndex + 3) % 4] -= roundScoresCopy[playerIndex] - roundScoresCopy[(playerIndex + 3) % 4]
    Player1.score += roundScores[0]
    Player2.score += roundScores[1]
    Player3.score += roundScores[2]
    Player4.score += roundScores[3]

    updateScores()
    startNextRound()

def advancePlayer():
    global barbuIndex

    barbuIndex += 1
    startNextBarbu()

def endGame():
    print("\nGame Over! Final Scores:")
    for player in players:
        print(f"{player.name}: {player.score} points")
startNextBarbu()