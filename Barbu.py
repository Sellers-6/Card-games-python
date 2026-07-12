from tkinter import *
import traceback
import pandas as pd
import os
from datetime import datetime
import Components as comp


class App:
    def __init__(self, root=None, component_module=None):
        self.root = root
        self.window = root
        self.comp = component_module
        self.players = []
        self.player_objects = []
        self.player_name_labels = []
        self.player_score_labels = []
        self.player_double_labels = []
        self.current_round = None
        self.barbu_index = 0
        self.rounds_remaining = 0
        self.doubler_index = 1
        self.doubles = [[0, 0, 0, 0] for _ in range(4)]
        self.p1_name = ""
        self.p2_name = ""
        self.p3_name = ""
        self.p4_name = ""
        self.confirm_round_choice_button = None
        self.current_round_label = None
        self.start_barbu_round_button = None
        self.remaining_choices_label = None
        self.t_button = None
        self.h_button = None
        self.two_button = None
        self.m_button = None
        self.q_button = None
        self.k_button = None


app = None
window = None

p1Name = ""
p2Name = ""
p3Name = ""
p4Name = ""
playerObjects = []
playerNameLabels = []
playerScoreLabels = []
playerDoubleLabels = []
currentRound = None
barbuIndex = 0
roundsRemaining = 0
doubles = [[0, 0, 0, 0] for _ in range(4)]
doublerIndex = 1
players = []
confirmRoundChoiceButton = None
currentRoundLabel = None
startBarbuRoundButton = None
remainingChoicesLabel = None
tButton = None
hButton = None
twoButton = None
mButton = None
qButton = None
kButton = None
congratulationsLabel = None
congraturlatoryImageLabel = None
p1Double = None
p2Double = None
p3Double = None
p4Double = None
p1DoubleCheckbutton = None
p2DoubleCheckbutton = None
p3DoubleCheckbutton = None
p4DoubleCheckbutton = None
player1ScoreTrumpsEntry = None
player2ScoreTrumpsEntry = None
player3ScoreTrumpsEntry = None
player4ScoreTrumpsEntry = None
player1ScoreHeartsEntry = None
player2ScoreHeartsEntry = None
player3ScoreHeartsEntry = None
player4ScoreHeartsEntry = None
player1ScoreMiséreEntry = None
player2ScoreMiséreEntry = None
player3ScoreMiséreEntry = None
player4ScoreMiséreEntry = None
player1ScoreQueensEntry = None
player2ScoreQueensEntry = None
player3ScoreQueensEntry = None
player4ScoreQueensEntry = None
p1Penult = None
p2Penult = None
p3Penult = None
p4Penult = None
p1Final = None
p2Final = None
p3Final = None
p4Final = None
p1King = None
p2King = None
p3King = None
p4King = None
p1RoundScores = []
p2RoundScores = []
p3RoundScores = []
p4RoundScores = []
p1Scores = []
p2Scores = []
p3Scores = []
p4Scores = []
p1Doubles = []
p2Doubles = []
p3Doubles = []
p4Doubles = []
roundHistory = []
backButton = None
ui_phase = None
suppress_undo_push = False


def safe_int_entry(entry_widget, default=0):
    try:
        s = entry_widget.get()
    except Exception:
        return default
    if s is None:
        return default
    s = str(s).strip()
    if s == "":
        return default
    try:
        return int(s)
    except ValueError:
        return default


# Undo stack for one-step back functionality
undo_stack = []

def save_snapshot():
    sync_app_state()
    normalize_doubles_matrix()
    snapshot = {
        'barbuIndex': barbuIndex,
        'player_scores': [p.score for p in playerObjects],
        'player_remainingRounds': [list(p.remainingRounds) for p in playerObjects],
        'player_doubles': [p.doubles for p in playerObjects],
        'doubles': [list(row) for row in doubles],
        'doublerIndex': doublerIndex,
        'roundsRemaining': roundsRemaining,
        'p1RoundScores': list(p1RoundScores),
        'p2RoundScores': list(p2RoundScores),
        'p3RoundScores': list(p3RoundScores),
        'p4RoundScores': list(p4RoundScores),
        'p1Scores': list(p1Scores),
        'p2Scores': list(p2Scores),
        'p3Scores': list(p3Scores),
        'p4Scores': list(p4Scores),
        'p1Doubles': list(p1Doubles),
        'p2Doubles': list(p2Doubles),
        'p3Doubles': list(p3Doubles),
        'p4Doubles': list(p4Doubles),
        'roundHistory': list(roundHistory),
        'currentRound': currentRound,
        'ui_phase': ui_phase,
    }
    return snapshot

def push_undo():
    global suppress_undo_push
    if suppress_undo_push:
        return
    try:
        snapshot = save_snapshot()
        undo_stack.append(snapshot)
        try:
            print("push_undo: saved snapshot ui_phase=", snapshot.get('ui_phase'), "barbuIndex=", snapshot.get('barbuIndex'), "doublerIndex=", snapshot.get('doublerIndex'), "roundsRemaining=", snapshot.get('roundsRemaining'))
            # print short call stack to identify who triggered push_undo
            stack = traceback.extract_stack()[:-1]
            callers = stack[-4:]
            print("push_undo called from:")
            for f in callers:
                print(f"  {f.filename}:{f.lineno} in {f.name}")
        except Exception:
            pass
    except Exception:
        pass
    # enable backButton if present
    try:
        if backButton is not None:
            backButton.config(state=ACTIVE)
    except Exception:
        pass

def normalize_doubles_matrix():
    global doubles
    if not isinstance(doubles, list):
        doubles = [[0,0,0,0] for _ in range(4)]
        return
    normalized = []
    for row in doubles:
        if not isinstance(row, (list, tuple)):
            row_list = []
        else:
            row_list = list(row)
        if len(row_list) < 4:
            row_list += [0] * (4 - len(row_list))
        elif len(row_list) > 4:
            row_list = row_list[:4]
        normalized.append(row_list)
    while len(normalized) < 4:
        normalized.append([0,0,0,0])
    doubles = normalized


def restore_snapshot(snapshot):
    global barbuIndex, doubles, p1RoundScores, p2RoundScores, p3RoundScores, p4RoundScores
    global p1Scores, p2Scores, p3Scores, p4Scores, p1Doubles, p2Doubles, p3Doubles, p4Doubles, roundHistory, currentRound, ui_phase, doublerIndex, roundsRemaining
    sync_app_state()
    barbuIndex = snapshot.get('barbuIndex', 0)
    scores = snapshot.get('player_scores', [0,0,0,0])
    rems = snapshot.get('player_remainingRounds', [[],[],[],[]])
    p_doubles = snapshot.get('player_doubles', [0,0,0,0])
    doubles = [list(row) for row in snapshot.get('doubles', [[0,0,0,0] for _ in range(4)])]
    normalize_doubles_matrix()

    # restore playerObjects
    # Only restore for indices that exist in both snapshot and current playerObjects
    n = min(len(playerObjects), len(scores))
    for i in range(n):
        try:
            playerObjects[i].score = scores[i]
        except Exception:
            pass
        try:
            playerObjects[i].remainingRounds = list(rems[i])
        except Exception:
            pass
        try:
            playerObjects[i].doubles = p_doubles[i]
        except Exception:
            pass

    p1RoundScores[:] = list(snapshot.get('p1RoundScores', []))
    p2RoundScores[:] = list(snapshot.get('p2RoundScores', []))
    p3RoundScores[:] = list(snapshot.get('p3RoundScores', []))
    p4RoundScores[:] = list(snapshot.get('p4RoundScores', []))
    p1Scores[:] = list(snapshot.get('p1Scores', []))
    p2Scores[:] = list(snapshot.get('p2Scores', []))
    p3Scores[:] = list(snapshot.get('p3Scores', []))
    p4Scores[:] = list(snapshot.get('p4Scores', []))
    p1Doubles[:] = list(snapshot.get('p1Doubles', []))
    p2Doubles[:] = list(snapshot.get('p2Doubles', []))
    p3Doubles[:] = list(snapshot.get('p3Doubles', []))
    p4Doubles[:] = list(snapshot.get('p4Doubles', []))
    roundHistory[:] = list(snapshot.get('roundHistory', []))
    currentRound = snapshot.get('currentRound', None)
    doublerIndex = snapshot.get('doublerIndex', doublerIndex)
    roundsRemaining = snapshot.get('roundsRemaining', roundsRemaining)
    ui_phase = snapshot.get('ui_phase', 'splash') or 'splash'

    try:
        print("restore_snapshot: restoring ui_phase=", ui_phase, "barbuIndex=", barbuIndex, "doublerIndex=", doublerIndex, "roundsRemaining=", roundsRemaining)
    except Exception:
        pass
    # update UI labels
    for i in range(4):
        try:
            playerScoreLabels[i].config(text = playerObjects[i].score)
            playerDoubleLabels[i].config(text = "Doubles: " + str(playerObjects[i].doubles))
            playerNameLabels[i].config(fg = "black")
        except Exception:
            pass
    try:
        playerNameLabels[barbuIndex].config(fg = "purple")
    except Exception:
        pass

def hide_all_game_frames():
    for frame in [barbuSplashFrame, roundChoice, doublingFrame, scoringTrumpsFrame, scoringHeartsFrame,
                  scoringNoLastTwoFrame, scoringMiséreFrame, scoringQueensFrame, scoringKingOfHeartsFrame,
                  endBarbuGameFrame]:
        try:
            frame.grid_forget()
        except Exception:
            pass


def show_splash_frame():
    barbuSplashFrame.grid(row=1, column=0, sticky='s')
    try:
        startBarbuRoundButton.config(text = "Start Barbu round for " + players[barbuIndex])
        remainingChoicesLabel.config(text = "Player " + players[barbuIndex] + ", choose a round from the remaining options:")
    except Exception:
        pass


def show_round_choice_ui():
    resetSunkenRoundButtons()
    roundChoice.grid(row=1, column=0, sticky='n')
    try:
        remainingChoicesLabel.config(text = "Player " + players[barbuIndex] + ", choose a round from the remaining options:")
        if currentRound is None:
            confirmRoundChoiceButton.config(state = DISABLED)
        else:
            confirmRoundChoiceButton.config(state = ACTIVE)
    except Exception:
        pass


def show_doubling_ui():
    doublingFrame.grid(row=2, column=0, sticky='s')
    try:
        currentRoundLabel.config(text = "Current round: " + str(currentRound))
    except Exception:
        pass


def show_scoring_ui(frame):
    frame.grid(row=2, column=0)


def show_ui_phase(phase):
    if phase == "splash":
        show_splash_frame()
    elif phase == "round_choice":
        show_round_choice_ui()
    elif phase == "doubling":
        show_doubling_ui()
    elif phase == "scoring_trumps":
        show_scoring_ui(scoringTrumpsFrame)
    elif phase == "scoring_hearts":
        show_scoring_ui(scoringHeartsFrame)
    elif phase == "scoring_no_last_two":
        show_scoring_ui(scoringNoLastTwoFrame)
    elif phase == "scoring_misere":
        show_scoring_ui(scoringMiséreFrame)
    elif phase == "scoring_queens":
        show_scoring_ui(scoringQueensFrame)
    elif phase == "scoring_king_of_hearts":
        show_scoring_ui(scoringKingOfHeartsFrame)
    elif phase == "end_game":
        endBarbuGame()


def undo_one_step():
    if len(undo_stack) == 0:
        return
    snapshot = undo_stack.pop()
    try:
        print("undo_one_step: popped snapshot ui_phase=", snapshot.get('ui_phase'), "barbuIndex=", snapshot.get('barbuIndex'), "doublerIndex=", snapshot.get('doublerIndex'))
    except Exception:
        pass
    global suppress_undo_push, ui_phase, window
    suppress_undo_push = True
    try:
        restore_snapshot(snapshot)
        hide_all_game_frames()
        if ui_phase is None:
            ui_phase = 'splash'
        print("undo_one_step: showing ui_phase=", ui_phase)
        show_ui_phase(ui_phase)
    except Exception as e:
        print("Undo failed:", e)
    # keep suppress_undo_push True for a short time to allow any queued widget callbacks
    # (which might call push_undo) to run without adding new snapshots
    def _reset_suppress():
        global suppress_undo_push
        suppress_undo_push = False

    try:
        if window is not None:
            window.after(300, _reset_suppress)
        else:
            _reset_suppress()
    except Exception:
        _reset_suppress()
    # disable backButton if stack is now empty
    try:
        if backButton is not None and len(undo_stack) == 0:
            backButton.config(state=DISABLED)
    except Exception:
        pass


def set_app(root, component_module):
    global app, window, comp
    app = App(root, component_module)
    window = root
    comp = component_module
    initialize_ui()


def sync_app_state():
    if app is None:
        return
    app.p1_name = p1Name
    app.p2_name = p2Name
    app.p3_name = p3Name
    app.p4_name = p4Name
    app.players = players if players else [p1Name, p2Name, p3Name, p4Name]
    app.player_objects = playerObjects
    app.player_name_labels = playerNameLabels
    app.player_score_labels = playerScoreLabels
    app.player_double_labels = playerDoubleLabels
    app.current_round = currentRound
    app.barbu_index = barbuIndex
    app.rounds_remaining = roundsRemaining
    app.doubler_index = doublerIndex
    app.doubles = doubles
    app.confirm_round_choice_button = confirmRoundChoiceButton
    app.current_round_label = currentRoundLabel
    app.start_barbu_round_button = startBarbuRoundButton
    app.remaining_choices_label = remainingChoicesLabel
    app.t_button = tButton
    app.h_button = hButton
    app.two_button = twoButton
    app.m_button = mButton
    app.q_button = qButton
    app.k_button = kButton


def initialize_ui():
    global barbuNameFrame, player1NameFrame, player2NameFrame, player3NameFrame, player4NameFrame
    global barbuGameFrame, scoreboardFrame, roundChoice, doublingFrame
    global scoringTrumpsFrame, scoringHeartsFrame, scoringNoLastTwoFrame, scoringMiséreFrame, scoringQueensFrame, scoringKingOfHeartsFrame
    global barbuSplashFrame, endBarbuGameFrame
    global player1ScoreTrumpsFrame, player2ScoreTrumpsFrame, player3ScoreTrumpsFrame, player4ScoreTrumpsFrame
    global player1ScoreHeartsFrame, player2ScoreHeartsFrame, player3ScoreHeartsFrame, player4ScoreHeartsFrame
    global player1ScoreNoLastTwoFrame, player2ScoreNoLastTwoFrame, player3ScoreNoLastTwoFrame, player4ScoreNoLastTwoFrame
    global player1ScoreMiséreFrame, player2ScoreMiséreFrame, player3ScoreMiséreFrame, player4ScoreMiséreFrame
    global player1ScoreQueensFrame, player2ScoreQueensFrame, player3ScoreQueensFrame, player4ScoreQueensFrame
    global player1ScoreKingOfHeartsFrame, player2ScoreKingOfHeartsFrame, player3ScoreKingOfHeartsFrame, player4ScoreKingOfHeartsFrame
    global upperChoicesFrame
    global namesLabel, submitNamesButton, player1Label, player1Entry, player2Label, player2Entry, player3Label, player3Entry, player4Label, player4Entry
    global tButton, hButton, twoButton, mButton, qButton, kButton

    ## Barbu frames ##

    barbuNameFrame = Frame(window, bg="#2596be", bd=3, relief="ridge") # Parent frame for name entry screen

    player1NameFrame = Frame(barbuNameFrame, bg="#ae7de0", bd=3, relief="ridge")
    player2NameFrame = Frame(barbuNameFrame, bg="#ae7de0", bd=3, relief="ridge")
    player3NameFrame = Frame(barbuNameFrame, bg="#ae7de0", bd=3, relief="ridge")
    player4NameFrame = Frame(barbuNameFrame, bg="#ae7de0", bd=3, relief="ridge")

    barbuGameFrame = Frame(window) # Parent frame for barbuGame function

    scoreboardFrame = Frame(barbuGameFrame) # Scoreboard frame should ALWAYS be displayed when playing Barbu

    roundChoice = Frame(barbuGameFrame) # Round Choice frame only displayed during round choice phase

    doublingFrame = Frame(barbuGameFrame) # Doubling frame only displayed during doubling phase

    scoringTrumpsFrame = Frame(barbuGameFrame)  # Scoring frames only displayed when entering scores 
    scoringHeartsFrame = Frame(barbuGameFrame)
    scoringNoLastTwoFrame = Frame(barbuGameFrame)
    scoringMiséreFrame = Frame(barbuGameFrame)
    scoringQueensFrame = Frame(barbuGameFrame)
    scoringKingOfHeartsFrame = Frame(barbuGameFrame) 

    barbuSplashFrame = Frame(barbuGameFrame) # Only displays when a new Barbu is selected

    endBarbuGameFrame = Frame(barbuGameFrame) # Displays at the end, congratulates the winner, maybe shows a graph of scores and doubles???

    player1ScoreTrumpsFrame = Frame(scoringTrumpsFrame)
    player2ScoreTrumpsFrame = Frame(scoringTrumpsFrame)
    player3ScoreTrumpsFrame = Frame(scoringTrumpsFrame)
    player4ScoreTrumpsFrame = Frame(scoringTrumpsFrame)

    player1ScoreHeartsFrame = Frame(scoringHeartsFrame)
    player2ScoreHeartsFrame = Frame(scoringHeartsFrame)
    player3ScoreHeartsFrame = Frame(scoringHeartsFrame)
    player4ScoreHeartsFrame = Frame(scoringHeartsFrame)

    player1ScoreNoLastTwoFrame = Frame(scoringNoLastTwoFrame)
    player2ScoreNoLastTwoFrame = Frame(scoringNoLastTwoFrame)
    player3ScoreNoLastTwoFrame = Frame(scoringNoLastTwoFrame)
    player4ScoreNoLastTwoFrame = Frame(scoringNoLastTwoFrame)

    player1ScoreMiséreFrame = Frame(scoringMiséreFrame)
    player2ScoreMiséreFrame = Frame(scoringMiséreFrame)
    player3ScoreMiséreFrame = Frame(scoringMiséreFrame)
    player4ScoreMiséreFrame = Frame(scoringMiséreFrame)

    player1ScoreQueensFrame = Frame(scoringQueensFrame)
    player2ScoreQueensFrame = Frame(scoringQueensFrame)
    player3ScoreQueensFrame = Frame(scoringQueensFrame)
    player4ScoreQueensFrame = Frame(scoringQueensFrame)

    player1ScoreKingOfHeartsFrame = Frame(scoringKingOfHeartsFrame)
    player2ScoreKingOfHeartsFrame = Frame(scoringKingOfHeartsFrame)
    player3ScoreKingOfHeartsFrame = Frame(scoringKingOfHeartsFrame)
    player4ScoreKingOfHeartsFrame = Frame(scoringKingOfHeartsFrame)

    upperChoicesFrame = Frame(roundChoice) 

    ## Barbu buttons, labels, and other widgets ##

    namesLabel = Label(barbuNameFrame, text = "Enter the player names:", font = ("Calibri", 20, "bold"), bg="#ae7de0", bd=3, relief="ridge")

    submitNamesButton = Button(barbuNameFrame, text = "Submit names", font = ('Arial', 20), bg="#ae7de0", bd=3, relief="ridge", command = lambda: submitNames())

    player1Label = Label(player1NameFrame)
    player1Label.config(text = "First Barbu", font = ('Arial', 20), bg="#ae7de0", bd=3, relief="ridge" )

    player1Entry = Entry(player1NameFrame)
    player1Entry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)

    player2Label = Label(player2NameFrame)
    player2Label.config(text = "Second Barbu", font = ('Arial', 20), bg="#ae7de0", bd=3, relief="ridge")

    player2Entry = Entry(player2NameFrame)
    player2Entry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)

    player3Label = Label(player3NameFrame)
    player3Label.config(text = "Third Barbu", font = ('Arial', 20), bg="#ae7de0", bd=3, relief="ridge")

    player3Entry = Entry(player3NameFrame)
    player3Entry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)

    player4Label = Label(player4NameFrame)
    player4Label.config(text = "Fourth Barbu", font = ('Arial', 20), bg="#ae7de0", bd=3, relief="ridge")

    player4Entry = Entry(player4NameFrame)
    player4Entry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5) 

    tButton = Button(barbuNameFrame, image = comp.tImage, state = DISABLED)
    hButton = Button(barbuNameFrame, image = comp.hImage, state = DISABLED)
    twoButton = Button(barbuNameFrame, image = comp.twoImage, state = DISABLED)
    mButton = Button(barbuNameFrame, image = comp.mImage, state = DISABLED)
    qButton = Button(barbuNameFrame, image = comp.qImage, state = DISABLED)
    kButton = Button(barbuNameFrame, image = comp.kImage, state = DISABLED)

## Barbu functions ##

def submitNames():
    global p1Name, p2Name, p3Name, p4Name
    p1Name = player1Entry.get()
    p2Name = player2Entry.get()
    p3Name = player3Entry.get()
    p4Name = player4Entry.get()
    sync_app_state()
    app.p1_name = p1Name
    app.p2_name = p2Name
    app.p3_name = p3Name
    app.p4_name = p4Name
    if (p1Name == "" or p2Name == "" or p3Name == "" or p4Name == "" or 
        p1Name == p2Name or p1Name == p3Name or p1Name == p4Name or 
        p2Name == p3Name or p2Name == p4Name or p3Name == p4Name):
        # Put error message window thingy here
        print("Not accepted")
    else:
        barbuNameFrame.destroy()
        barbuGame()

def barbuNameEntry(): # First Barbu Function   
    ### Grid layout ###
    # Arrange labels and entries inside each player name frame
    player1Label.grid(row=0, column=0)
    player1Entry.grid(row=1, column=0)
    player2Label.grid(row=0, column=0)
    player2Entry.grid(row=1, column=0)
    player3Label.grid(row=0, column=0)
    player3Entry.grid(row=1, column=0)
    player4Label.grid(row=0, column=0)
    player4Entry.grid(row=1, column=0)

    # Place the player name frames side-by-side within barbuNameFrame
    player1NameFrame.grid(row=1, column=0, padx=6, pady=6)
    player2NameFrame.grid(row=1, column=1, padx=6, pady=6)
    player3NameFrame.grid(row=1, column=2, padx=6, pady=6)
    player4NameFrame.grid(row=1, column=3, padx=6, pady=6)

    namesLabel.grid(row=0, column=0, columnspan=4, pady=(8,8))
    submitNamesButton.grid(row=2, column=0, columnspan=4, pady=(8,8))

    # Place the barbuNameFrame on the root window using grid
    barbuNameFrame.grid(row=1, column=1)

def resetSunkenRoundButtons():
    # Reset relief and remove the purple highlight/border
    tButton.config(relief = RAISED, bd=2, highlightthickness=0)
    hButton.config(relief = RAISED, bd=2, highlightthickness=0)
    twoButton.config(relief = RAISED, bd=2, highlightthickness=0)
    mButton.config(relief = RAISED, bd=2, highlightthickness=0)
    qButton.config(relief = RAISED, bd=2, highlightthickness=0)
    kButton.config(relief = RAISED, bd=2, highlightthickness=0)

def confirmRound(round):
    global currentRound, barbuIndex
    sync_app_state()
    # Map round display names to internal codes used in remainingRounds
    round_code_map = {
        "Trumps": "T",
        "Hearts": "H",
        "No Last 2": "2",
        "Misére": "M",
        "Queens": "Q",
        "King of Hearts": "K",
    }

    code = round_code_map.get(round)
    # If we don't have the current barbu or the code isn't in that player's remainingRounds,
    # ignore the selection to avoid re-entering an already-chosen round.
    if code is None:
        return
    if app is not None:
        remaining = app.doubles and []
    try:
        remaining = playerObjects[barbuIndex].remainingRounds
    except Exception:
        remaining = []

    if code not in remaining:
        # Reset visuals and keep confirm disabled
        resetSunkenRoundButtons()
        confirmRoundChoiceButton.config(state = DISABLED)
        return

    push_undo()
    currentRound = round
    resetSunkenRoundButtons()
    confirmRoundChoiceButton.config(state = ACTIVE)
    if (round == "Trumps"):
        tButton.config(relief = SUNKEN, bd=6, highlightthickness=4, highlightbackground='purple', highlightcolor='purple')
    elif (round == "Hearts"):
        hButton.config(relief = SUNKEN, bd=6, highlightthickness=4, highlightbackground='purple', highlightcolor='purple')
    elif (round == "No Last 2"):
        twoButton.config(relief = SUNKEN, bd=6, highlightthickness=4, highlightbackground='purple', highlightcolor='purple')
    elif (round == "Misére"):
        mButton.config(relief = SUNKEN, bd=6, highlightthickness=4, highlightbackground='purple', highlightcolor='purple')
    elif (round == "Queens"):
        qButton.config(relief = SUNKEN, bd=6, highlightthickness=4, highlightbackground='purple', highlightcolor='purple')
    elif (round == "King of Hearts"):
        kButton.config(relief = SUNKEN, bd=6, highlightthickness=4, highlightbackground='purple', highlightcolor='purple')
    else:
        print("Error in confirmRound function") # Should never be reached  

def barbuSplashScreen():
    sync_app_state()
    hide_all_game_frames()
    global ui_phase
    ui_phase = "splash"
    for i in range (0,4):
        playerObjects[i].doubles = 0
        playerDoubleLabels[i].config(text = "Doubles: " + str(playerObjects[i].doubles))
    tButton.config(state = ACTIVE, image = comp.tImage) 
    hButton.config(state = ACTIVE, image = comp.hImage) 
    twoButton.config(state = ACTIVE, image = comp.twoImage) 
    mButton.config(state = ACTIVE, image = comp.mImage) 
    qButton.config(state = ACTIVE, image = comp.qImage) 
    kButton.config(state = ACTIVE, image = comp.kImage) 

    for i in range (0,4):
        playerObjects[i].doubles = 0
        playerNameLabels[i].config(fg = "black")
    playerNameLabels[barbuIndex].config(fg = "purple")

    startBarbuRoundButton.config(text = "Start Barbu round for " + players[barbuIndex])
    remainingChoicesLabel.config(text = "Player " + players[barbuIndex] + ", choose a round from the remaining options:")

    # Place the splash frame inside barbuGameFrame
    barbuSplashFrame.grid(row=1, column=0, sticky='s')

def roundSelect(barbu):
    global barbuIndex, roundsRemaining, doubles, doublerIndex, congratulationsLabel, ui_phase
    barbuSplashFrame.grid_forget()
    sync_app_state()
    # Ensure no round button remains visually selected from a previous state
    resetSunkenRoundButtons()
    roundsRemaining = 6
    if "T" not in barbu.remainingRounds:
        tButton.config(state = DISABLED, image = comp.tImageX)
        roundsRemaining -= 1
    if "H" not in barbu.remainingRounds:
        hButton.config(state = DISABLED, image = comp.hImageX)
        roundsRemaining -= 1 
    if "2" not in barbu.remainingRounds:
        twoButton.config(state = DISABLED, image = comp.twoImageX) 
        roundsRemaining -= 1
    if "M" not in barbu.remainingRounds:
        mButton.config(state = DISABLED, image = comp.mImageX) 
        roundsRemaining -= 1
    if "Q" not in barbu.remainingRounds:
        qButton.config(state = DISABLED, image = comp.qImageX) 
        roundsRemaining -= 1
    if "K" not in barbu.remainingRounds:
        kButton.config(state = DISABLED, image = comp.kImageX) 
        roundsRemaining -= 1 
    if barbu.remainingRounds == []:
        if barbuIndex == 3:
            ### End of the Barbu game, need to find the winner, display the congratulations screen, and store the game data in the csv file ###
            writeGameData()

            winnerIndex = findWinnerIndex()
            winner = players[winnerIndex]
            winnerScore = playerObjects[winnerIndex].score
            congratulationsLabel.config(text = "Congratulations " + winner + ", you won this game of Barbu with a score of " + str(winnerScore) + "!")
            ui_phase = "end_game"
            endBarbuGame()
        else:
            barbuIndex += 1
            barbuSplashScreen()
    else:
        doublerIndex = (barbuIndex + 1) % 4 
        doubles = [[0, 0, 0, 0] for _ in range(4)]
        sync_app_state()
        ui_phase = "round_choice"
        # Show roundChoice using grid inside barbuGameFrame
        roundChoice.grid(row=1, column=0, sticky='n')

def doublingBids():
    print("doublingBids() entered with currentRound=", currentRound, "barbuIndex=", barbuIndex)
    sync_app_state()
    global ui_phase
    ui_phase = "doubling"
    # Map display names to codes
    round_code_map = {
        "Trumps": "T",
        "Hearts": "H",
        "No Last 2": "2",
        "Misére": "M",
        "Queens": "Q",
        "King of Hearts": "K",
    }

    code = round_code_map.get(currentRound)
    try:
        remaining = playerObjects[barbuIndex].remainingRounds
    except Exception:
        remaining = []

    # If the round has already been taken, reset UI and return to round selection
    if code is None or code not in remaining:
        resetSunkenRoundButtons()
        confirmRoundChoiceButton.config(state = DISABLED)
        roundChoice.grid(row = 1, column = 0)
        return

    currentRoundLabel.config(text = "Current round: " + currentRound) # Displays the current round

    roundChoice.grid_forget() # Hides the round choice frame

    resetDoublingCheckbuttons((barbuIndex + 1) % 4) # Starts the doubling with the player to the left of the Barbu (to the right in terms of the scoreboard)
                                                    # Displays active double buttons for all players except the active doubler

    doublingFrame.grid(row=2, column=0, sticky='s') # Displays the doubling frame      

def submitDoubles():
    global barbuIndex
    global doublerIndex
    global doubles
    global p1Double, p2Double, p3Double, p4Double
    sync_app_state()

    # Save state before committing doubles
    push_undo()

    normalize_doubles_matrix()
    if barbuIndex == doublerIndex:
        doublingFrame.grid_forget()

        for i in range(4):
            try:
                if doubles[i][barbuIndex] == 1:
                    playerObjects[i].doubles += 1
            except Exception:
                pass

        scoringFunction()
    
    
    for i in range (0,4):
        playerDoubleLabels[i].config(text = "Doubles: " + str(playerObjects[i].doubles))

    doubles[doublerIndex] = [p1Double.get(), p2Double.get(), p3Double.get(), p4Double.get()]
    doublerIndex = (doublerIndex + 1) % 4

    if doublerIndex == barbuIndex:
        redoublingBids()
    else:
        resetDoublingCheckbuttons(doublerIndex)

def redoublingBids():
    resetDoublingCheckbuttons(barbuIndex)

    global doubles
    global p1DoubleCheckbutton, p2DoubleCheckbutton, p3DoubleCheckbutton, p4DoubleCheckbutton
    sync_app_state()
    doubles[barbuIndex] = [0, 0, 0, 0]
    # allow undo before redoubling step
    push_undo()

    # Safely check doubles matrix entries
    try:
        if len(doubles) > 0 and len(doubles[0]) > barbuIndex and doubles[0][barbuIndex] == 0:
            p1DoubleCheckbutton.config(state = DISABLED, indicatoron=False, compound = "bottom", image=comp.unchecked, selectimage=comp.checked)
    except Exception:
        pass
    try:
        if len(doubles) > 1 and len(doubles[1]) > barbuIndex and doubles[1][barbuIndex] == 0:
            p2DoubleCheckbutton.config(state = DISABLED, indicatoron=False, compound = "bottom", image=comp.unchecked, selectimage=comp.checked)
    except Exception:
        pass
    try:
        if len(doubles) > 2 and len(doubles[2]) > barbuIndex and doubles[2][barbuIndex] == 0:
            p3DoubleCheckbutton.config(state = DISABLED, indicatoron=False, compound = "bottom", image=comp.unchecked, selectimage=comp.checked)
    except Exception:
        pass
    try:
        if len(doubles) > 3 and len(doubles[3]) > barbuIndex and doubles[3][barbuIndex] == 0:
            p4DoubleCheckbutton.config(state = DISABLED, indicatoron=False, compound = "bottom", image=comp.unchecked, selectimage=comp.checked)
    except Exception:
        pass

def resetDoublingCheckbuttons(doublerIndex):
    global p1Double, p2Double, p3Double, p4Double
    global p1DoubleCheckbutton, p2DoubleCheckbutton, p3DoubleCheckbutton, p4DoubleCheckbutton
    p1Double.set(0)
    p2Double.set(0)
    p3Double.set(0)
    p4Double.set(0)
    p1DoubleCheckbutton.config(state = ACTIVE, indicatoron=False, compound = "bottom", image=comp.unchecked, selectimage=comp.checked)
    p2DoubleCheckbutton.config(state = ACTIVE, indicatoron=False, compound = "bottom", image=comp.unchecked, selectimage=comp.checked)
    p3DoubleCheckbutton.config(state = ACTIVE, indicatoron=False, compound = "bottom", image=comp.unchecked, selectimage=comp.checked)
    p4DoubleCheckbutton.config(state = ACTIVE, indicatoron=False, compound = "bottom", image=comp.unchecked, selectimage=comp.checked)
    if doublerIndex == 0:
        p1DoubleCheckbutton.config(state = DISABLED)
    elif doublerIndex == 1:
        p2DoubleCheckbutton.config(state = DISABLED)
    elif doublerIndex == 2:
        p3DoubleCheckbutton.config(state = DISABLED)
    elif doublerIndex == 3:
        p4DoubleCheckbutton.config(state = DISABLED)
    if doublerIndex != barbuIndex:
        forceDouble(doublerIndex)
    
def forceDouble(doublerIndex):
    global roundsRemaining
    global doubles
    global p1Double, p2Double, p3Double, p4Double
    global p1DoubleCheckbutton, p2DoubleCheckbutton, p3DoubleCheckbutton, p4DoubleCheckbutton
    sync_app_state()
    if roundsRemaining == 2:
        if playerObjects[doublerIndex].doubles == 0:
            if barbuIndex == 0:
                p1Double.set(1)
                p1DoubleCheckbutton.config(state = DISABLED)
            elif barbuIndex == 1:
                p2Double.set(1)
                p2DoubleCheckbutton.config(state = DISABLED)
            elif barbuIndex == 2:
                p3Double.set(1)
                p3DoubleCheckbutton.config(state = DISABLED)
            elif barbuIndex == 3:
                p4Double.set(1)
                p4DoubleCheckbutton.config(state = DISABLED)
    elif roundsRemaining == 1:
        if playerObjects[doublerIndex].doubles == 1:
            if barbuIndex == 0:
                p1Double.set(1)
                p1DoubleCheckbutton.config(state = DISABLED)
            elif barbuIndex == 1:
                p2Double.set(1)
                p2DoubleCheckbutton.config(state = DISABLED)
            elif barbuIndex == 2:
                p3Double.set(1)
                p3DoubleCheckbutton.config(state = DISABLED)
            elif barbuIndex == 3:
                p4Double.set(1)
                p4DoubleCheckbutton.config(state = DISABLED)

def scoringFunction():
    sync_app_state()
    if (currentRound == "Trumps"):
        scoreTrumps()
    elif (currentRound == "Hearts"):
        scoreHearts()
    elif (currentRound == "No Last 2"):
        scoreNoLastTwo()
    elif (currentRound == "Misére"):
        scoreMisére()
    elif (currentRound == "Queens"):
        scoreQueens()
    elif (currentRound == "King of Hearts"):
        scoreKingOfHearts()

def scoreTrumps():
    global ui_phase
    ui_phase = "scoring_trumps"
    scoringTrumpsFrame.grid(row=2, column=0)
    # Need 4 entries for each player to input the amount of tricks they got
    # The submit button should only appear once the number of tricks adds to 13

def checkTrumpsScore():
    global barbuIndex
    global player1ScoreTrumpsEntry, player2ScoreTrumpsEntry, player3ScoreTrumpsEntry, player4ScoreTrumpsEntry
    sync_app_state()

    p1ScoreTemp = safe_int_entry(player1ScoreTrumpsEntry) * 5
    p2ScoreTemp = safe_int_entry(player2ScoreTrumpsEntry) * 5
    p3ScoreTemp = safe_int_entry(player3ScoreTrumpsEntry) * 5
    p4ScoreTemp = safe_int_entry(player4ScoreTrumpsEntry) * 5

    tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

    if sum(tempScores) == 65:
        # Save state before committing scores and removing the round
        push_undo()
        player1ScoreTrumpsEntry.delete(0, "end")
        player2ScoreTrumpsEntry.delete(0, "end")
        player3ScoreTrumpsEntry.delete(0, "end")
        player4ScoreTrumpsEntry.delete(0, "end")

        scoringTrumpsFrame.grid_forget()

        updateScores(tempScores)

        try:
            playerObjects[barbuIndex].remainingRounds.remove("T")
        except ValueError:
            pass

        roundSelect(playerObjects[barbuIndex])
    else:
        pass # Pop-up window that displays error that the scores don't add up

def scoreHearts():
    global ui_phase
    ui_phase = "scoring_hearts"
    scoringHeartsFrame.grid(row=2, column=0)

def checkHeartsScore():
    global barbuIndex
    global player1ScoreHeartsEntry, player2ScoreHeartsEntry, player3ScoreHeartsEntry, player4ScoreHeartsEntry
    sync_app_state()

    p1ScoreTemp = safe_int_entry(player1ScoreHeartsEntry) * -1
    p2ScoreTemp = safe_int_entry(player2ScoreHeartsEntry) * -1
    p3ScoreTemp = safe_int_entry(player3ScoreHeartsEntry) * -1
    p4ScoreTemp = safe_int_entry(player4ScoreHeartsEntry) * -1

    tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

    if sum(tempScores) == -30:
        push_undo()
        player1ScoreHeartsEntry.delete(0, "end")
        player2ScoreHeartsEntry.delete(0, "end")
        player3ScoreHeartsEntry.delete(0, "end")
        player4ScoreHeartsEntry.delete(0, "end")

        scoringHeartsFrame.grid_forget()

        updateScores(tempScores)
        try:
            playerObjects[barbuIndex].remainingRounds.remove("H")
        except ValueError:
            pass

        roundSelect(playerObjects[barbuIndex])
    else:
        pass # Pop-up window that displays error that the scores don't add up

def scoreNoLastTwo():
    global ui_phase
    ui_phase = "scoring_no_last_two"
    scoringNoLastTwoFrame.grid(row=2, column=0)

def checkNoLastTwoScore():
    global barbuIndex, p1Penult, p2Penult, p3Penult, p4Penult, p1Final, p2Final, p3Final, p4Final
    sync_app_state()

    p1ScoreTemp = (int(p1Penult.get()) * -10) + (int(p1Final.get()) * -20)
    p2ScoreTemp = (int(p2Penult.get()) * -10) + (int(p2Final.get()) * -20)
    p3ScoreTemp = (int(p3Penult.get()) * -10) + (int(p3Final.get()) * -20)
    p4ScoreTemp = (int(p4Penult.get()) * -10) + (int(p4Final.get()) * -20)

    tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

    if sum(tempScores) == -30:
        push_undo()
        p1Penult.set(0)
        p2Penult.set(0)
        p3Penult.set(0)
        p4Penult.set(0)
        p1Final.set(0)
        p2Final.set(0)
        p3Final.set(0)
        p4Final.set(0)

        scoringNoLastTwoFrame.grid_forget()

        updateScores(tempScores)
        try:
            playerObjects[barbuIndex].remainingRounds.remove("2")
        except ValueError:
            pass

        roundSelect(playerObjects[barbuIndex])
    else:
        pass # Pop-up window that displays error that the scores don't add up
    # Need 8 buttons, two for each player, one being for the penultimate trick, one being for the final trick
    # Once one button is pressed, it should indent like the round choice. The submit button should only appear once 2 buttons are pressed

def scoreMisére():
    global ui_phase
    ui_phase = "scoring_misere"
    scoringMiséreFrame.grid(row=2, column=0)
    # Need 4 entries for each player to input the amount of tricks they got
    # The submit button should only appear once the number of tricks adds to 13

    pass

def checkMiséreScore():
    global barbuIndex
    global player1ScoreMiséreEntry, player2ScoreMiséreEntry, player3ScoreMiséreEntry, player4ScoreMiséreEntry
    sync_app_state()

    p1ScoreTemp = safe_int_entry(player1ScoreMiséreEntry) * -2
    p2ScoreTemp = safe_int_entry(player2ScoreMiséreEntry) * -2
    p3ScoreTemp = safe_int_entry(player3ScoreMiséreEntry) * -2
    p4ScoreTemp = safe_int_entry(player4ScoreMiséreEntry) * -2

    tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

    if sum(tempScores) == -26:
        push_undo()
        player1ScoreMiséreEntry.delete(0, "end")
        player2ScoreMiséreEntry.delete(0, "end")
        player3ScoreMiséreEntry.delete(0, "end")
        player4ScoreMiséreEntry.delete(0, "end")

        scoringMiséreFrame.grid_forget()

        updateScores(tempScores)
        try:
            playerObjects[barbuIndex].remainingRounds.remove("M")
        except ValueError:
            pass

        roundSelect(playerObjects[barbuIndex])
    else:
        pass # Pop-up window that displays error that the scores don't add up

def scoreQueens():
    global ui_phase
    ui_phase = "scoring_queens"
    scoringQueensFrame.grid(row=2, column=0)
    # Need 4 entries for each player to input the amount of queens they got
    # The submit button should only appear once the number of queens adds to 24
    
    pass

def checkQueensScore():
    global barbuIndex
    global player1ScoreQueensEntry, player2ScoreQueensEntry, player3ScoreQueensEntry, player4ScoreQueensEntry
    sync_app_state()

    p1ScoreTemp = safe_int_entry(player1ScoreQueensEntry) * -6
    p2ScoreTemp = safe_int_entry(player2ScoreQueensEntry) * -6
    p3ScoreTemp = safe_int_entry(player3ScoreQueensEntry) * -6
    p4ScoreTemp = safe_int_entry(player4ScoreQueensEntry) * -6

    tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

    if sum(tempScores) == -24:
        push_undo()
        player1ScoreQueensEntry.delete(0, "end")
        player2ScoreQueensEntry.delete(0, "end")
        player3ScoreQueensEntry.delete(0, "end")
        player4ScoreQueensEntry.delete(0, "end")

        scoringQueensFrame.grid_forget()

        updateScores(tempScores)
        try:
            playerObjects[barbuIndex].remainingRounds.remove("Q")
        except ValueError:
            pass

        roundSelect(playerObjects[barbuIndex])
    else:
        pass # Pop-up window that displays error that the scores don't add up

def scoreKingOfHearts():
    global ui_phase
    ui_phase = "scoring_king_of_hearts"
    scoringKingOfHeartsFrame.grid(row=2, column=0)
    # Need 4 checkbuttons, where only one can be selected at a time. Submit button should only appear once a checkbutton is selected. 

    pass

def checkKingOfHeartsScore():
    global barbuIndex, p1King, p2King, p3King, p4King
    sync_app_state()

    p1ScoreTemp = int(p1King.get()) * -20
    p2ScoreTemp = int(p2King.get()) * -20
    p3ScoreTemp = int(p3King.get()) * -20
    p4ScoreTemp = int(p4King.get()) * -20

    tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

    if sum(tempScores) == -20:
        push_undo()
        p1King.set(0)
        p2King.set(0)
        p3King.set(0)
        p4King.set(0)

        scoringKingOfHeartsFrame.grid_forget()

        updateScores(tempScores)

        playerObjects[barbuIndex].remainingRounds.remove("K")

        roundSelect(playerObjects[barbuIndex])
    else:
        pass # Pop-up window that displays error that the scores don't add up

def updateScores(tempScores):
    sync_app_state()
    playerObjects[0].score += tempScores[0]   
    playerObjects[1].score += tempScores[1]
    playerObjects[2].score += tempScores[2]
    playerObjects[3].score += tempScores[3]

    for i in range (0,4):
        for j in range (0,4):
            if doubles[i][j] == 1:
                playerObjects[i].score += tempScores[i] - tempScores[j] # Doubling scoring
                playerObjects[j].score -= tempScores[i] - tempScores[j]

    playerScoreLabels[0].config(text = playerObjects[0].score)
    playerScoreLabels[1].config(text = playerObjects[1].score)
    playerScoreLabels[2].config(text = playerObjects[2].score)
    playerScoreLabels[3].config(text = playerObjects[3].score)

    storeGameData(tempScores)

def uncheckFinalButtons(playerIndex):
    global p1Final, p2Final, p3Final, p4Final
    
    if playerIndex == 1:
        p2Final.set(0)
        p3Final.set(0)
        p4Final.set(0)
    elif playerIndex == 2:
        p1Final.set(0)
        p3Final.set(0)
        p4Final.set(0)
    elif playerIndex == 3:
        p1Final.set(0)
        p2Final.set(0)
        p4Final.set(0)
    elif playerIndex == 4:
        p1Final.set(0)
        p2Final.set(0)
        p3Final.set(0)

def uncheckPenultButtons(playerIndex):
    global p1Penult, p2Penult, p3Penult, p4Penult
    
    if playerIndex == 1:
        p2Penult.set(0)
        p3Penult.set(0)
        p4Penult.set(0)
    elif playerIndex == 2:
        p1Penult.set(0)
        p3Penult.set(0)
        p4Penult.set(0)
    elif playerIndex == 3:
        p1Penult.set(0)
        p2Penult.set(0)
        p4Penult.set(0)
    elif playerIndex == 4:
        p1Penult.set(0)
        p2Penult.set(0)
        p3Penult.set(0)
    
def uncheckKingButtons(playerIndex):
    global p1King, p2King, p3King, p4King
    
    if playerIndex == 1:
        p2King.set(0)
        p3King.set(0)
        p4King.set(0)
    elif playerIndex == 2:
        p1King.set(0)
        p3King.set(0)
        p4King.set(0)
    elif playerIndex == 3:
        p1King.set(0)
        p2King.set(0)
        p4King.set(0)
    elif playerIndex == 4:
        p1King.set(0)
        p2King.set(0)
        p3King.set(0)

def findWinnerIndex():
    winner = playerObjects[0]
    for player in playerObjects:
        if player.score > winner.score:
            winner = player
    return playerObjects.index(winner)

def endBarbuGame():
    endBarbuGameFrame.grid(row = 2, column = 0)

def returnToGameMenu():
    barbuGameFrame.destroy()
    import CardGames as card_games
    card_games.chooseGame()

def storeGameData(tempScores):
    global p1RoundScores, p2RoundScores, p3RoundScores, p4RoundScores
    global p1Scores, p2Scores, p3Scores, p4Scores
    global p1Doubles, p2Doubles, p3Doubles, p4Doubles, roundHistory

    p1RoundScores.append(tempScores[0])
    p2RoundScores.append(tempScores[1])
    p3RoundScores.append(tempScores[2])
    p4RoundScores.append(tempScores[3])
    p1Scores.append(playerObjects[0].score)
    p2Scores.append(playerObjects[1].score)
    p3Scores.append(playerObjects[2].score)
    p4Scores.append(playerObjects[3].score)
    p1Doubles.append(doubles[0])
    p2Doubles.append(doubles[1])
    p3Doubles.append(doubles[2])
    p4Doubles.append(doubles[3])
    roundHistory.append(currentRound)


def writeGameData():
    global p1RoundScores, p2RoundScores, p3RoundScores, p4RoundScores
    global p1Scores, p2Scores, p3Scores, p4Scores
    global p1Doubles, p2Doubles, p3Doubles, p4Doubles, roundHistory

    sync_app_state()
    # Build a dictionary for this game
    data = {
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Player1": p1Name,
        "Player2": p2Name,
        "Player3": p3Name,
        "Player4": p4Name,
        "Player1Score": [str(score) for score in p1Scores],
        "Player2Score": [str(score) for score in p2Scores],
        "Player3Score": [str(score) for score in p3Scores],
        "Player4Score": [str(score) for score in p4Scores],
        "Player1RoundScores": [str(score) for score in p1RoundScores],
        "Player2RoundScores": [str(score) for score in p2RoundScores],
        "Player3RoundScores": [str(score) for score in p3RoundScores],
        "Player4RoundScores": [str(score) for score in p4RoundScores],
        "Player1Doubles": [str(d) for d in p1Doubles],
        "Player2Doubles": [str(d) for d in p2Doubles],
        "Player3Doubles": [str(d) for d in p3Doubles],
        "Player4Doubles": [str(d) for d in p4Doubles],
        "RoundHistory": [str(r) for r in roundHistory],
    }

    # Convert to DataFrame
    df = pd.DataFrame([data])

    # Append to CSV if exists, otherwise create
    file_path = "barbuGameData.csv"
    if os.path.exists(file_path):
        df.to_csv(file_path, mode='a', index=False, header=False)
    else:
        df.to_csv(file_path, index=False)


def barbuGame():
    print("barbuGame() entered")
    global players, playerObjects, playerNameLabels, playerScoreLabels, playerDoubleLabels
    global barbuIndex, doublerIndex, doubles, currentRound
    global p1RoundScores, p2RoundScores, p3RoundScores, p4RoundScores
    global p1Scores, p2Scores, p3Scores, p4Scores
    global p1Doubles, p2Doubles, p3Doubles, p4Doubles, roundHistory
    global confirmRoundChoiceButton, currentRoundLabel, startBarbuRoundButton, remainingChoicesLabel
    global tButton, hButton, twoButton, mButton, qButton, kButton
    global congratulationsLabel, congraturlatoryImageLabel
    global p1Double, p2Double, p3Double, p4Double
    global p1DoubleCheckbutton, p2DoubleCheckbutton, p3DoubleCheckbutton, p4DoubleCheckbutton
    global player1ScoreTrumpsEntry, player2ScoreTrumpsEntry, player3ScoreTrumpsEntry, player4ScoreTrumpsEntry
    global player1ScoreHeartsEntry, player2ScoreHeartsEntry, player3ScoreHeartsEntry, player4ScoreHeartsEntry
    global player1ScoreMiséreEntry, player2ScoreMiséreEntry, player3ScoreMiséreEntry, player4ScoreMiséreEntry
    global player1ScoreQueensEntry, player2ScoreQueensEntry, player3ScoreQueensEntry, player4ScoreQueensEntry
    global p1Penult, p2Penult, p3Penult, p4Penult, p1Final, p2Final, p3Final, p4Final
    global p1King, p2King, p3King, p4King
    global backButton
    sync_app_state()
    ### Arrays for storing scores and doubles history ###

    p1RoundScores = []
    p2RoundScores = []
    p3RoundScores = []
    p4RoundScores = []
    p1Scores = []
    p2Scores = []
    p3Scores = []
    p4Scores = []
    p1Doubles = []
    p2Doubles = []
    p3Doubles = []
    p4Doubles = []
    roundHistory = []

    class Player:
        pass

    players = [p1Name, p2Name, p3Name, p4Name]
    sync_app_state()

    barbuIndex = 0
    doublerIndex = 1

    playerNameLabels = []
    playerScoreLabels = []
    playerDoubleLabels = []

    playerObjects = []

    doubles = [[0,0,0,0] for _ in range(4)]
    sync_app_state()

    for idx, name in enumerate(players):
        player = Player()
        player.name = name

        player.score = 0
        player.remainingRounds = ["T", "2", "H", "M", "Q", "K"]
        player.doubles = 0
        
        playerObjects.append(player)

        playerFrame = Frame(scoreboardFrame)

        nameLabel = Label(playerFrame, text = player.name, font = ("Aptos", 30, "bold"), fg = "black")
        scoreLabel = Label(playerFrame, text = player.score, font = ("Aptos", 30, "bold"), fg = "black")
        doubleLabel = Label(playerFrame, text = "Doubles: " + str(player.doubles), font = ("Aptos", 20), fg = "black")

        playerNameLabels.append(nameLabel)
        playerScoreLabels.append(scoreLabel)
        playerDoubleLabels.append(doubleLabel)

        ### Internal packing for scoreboard ###

        nameLabel.grid(row=0, column=0)
        doubleLabel.grid(row=1, column=0)
        scoreLabel.grid(row=2, column=0)
        
        playerFrame.grid(row=0, column=idx, padx=6)

    sync_app_state()
    playerNameLabels[0].config(fg = "purple")

    # Back button (persistent) placed in scoreboardFrame so it's always available
    backButton = Button(scoreboardFrame, text = "Back", font=("Aptos", 18), fg="black", command = lambda: undo_one_step())
    # Start disabled when undo stack empty
    if len(undo_stack) == 0:
        backButton.config(state=DISABLED)
    backButton.grid(row=1, column=3, sticky='e', pady=(8,0))
    

    ### Round selection widgets ### 

    def _on_start_barbu_round():
        try:
            print("Start Barbu button clicked; barbuIndex=", barbuIndex)
            push_undo()
            roundSelect(playerObjects[barbuIndex])
        except Exception as e:
            print("Error in startBarbuRound handler:", e)

    startBarbuRoundButton = Button(barbuSplashFrame, text = "Start Barbu round for " + players[barbuIndex], font = ("Aptos", 30), fg = "black", command = _on_start_barbu_round)

    remainingChoicesLabel = Label(upperChoicesFrame, text = "Player " + players[barbuIndex] + ", choose a round from the remaining options:", font = ("Aptos", 30), fg = "black")

    def _on_confirm_round_choice():
        push_undo()
        doublingBids()

    confirmRoundChoiceButton = Button(upperChoicesFrame, text = "Confirm round choice", font = ("Aptos", 20, "bold"), fg = "black", state = DISABLED, command = _on_confirm_round_choice)
    sync_app_state()

    tButton = Button(roundChoice, image = comp.tImage, relief = RAISED, command = lambda: confirmRound("Trumps"))
    hButton = Button(roundChoice, image = comp.hImage, relief = RAISED, command = lambda: confirmRound("Hearts"))
    twoButton = Button(roundChoice, image = comp.twoImage, relief = RAISED, command = lambda: confirmRound("No Last 2"))
    mButton = Button(roundChoice, image = comp.mImage, relief = RAISED, command = lambda: confirmRound("Misére"))
    qButton = Button(roundChoice, image = comp.qImage, relief = RAISED, command = lambda: confirmRound("Queens"))
    kButton = Button(roundChoice, image = comp.kImage, relief = RAISED, command = lambda: confirmRound("King of Hearts"))

    # Arrange the upper choices frame and round buttons within `roundChoice`
    upperChoicesFrame.grid(row=0, column=0, columnspan=6, sticky='ew', pady=6)
    tButton.grid(row=1, column=0, padx=6, pady=6)
    hButton.grid(row=1, column=1, padx=6, pady=6)
    twoButton.grid(row=1, column=2, padx=6, pady=6)
    mButton.grid(row=1, column=3, padx=6, pady=6)
    qButton.grid(row=1, column=4, padx=6, pady=6)
    kButton.grid(row=1, column=5, padx=6, pady=6)


    ### Doubling widgets ###

    currentRoundLabel = Label(doublingFrame, text = "", font = ("Aptos", 15), fg = "black")
    currentRoundLabel.grid(row=0, column=0)

    p1Double = IntVar()
    p2Double = IntVar()
    p3Double = IntVar()
    p4Double = IntVar()

    p1DoubleCheckbutton = Checkbutton(doublingFrame, text= "Double " + p1Name + "?", variable = p1Double, font = ('Arial', 15), bd = 5, command=lambda: push_undo())
    p2DoubleCheckbutton = Checkbutton(doublingFrame, text= "Double " + p2Name + "?", variable = p2Double, font = ('Arial', 15), bd = 5, command=lambda: push_undo())
    p3DoubleCheckbutton = Checkbutton(doublingFrame, text= "Double " + p3Name + "?", variable = p3Double, font = ('Arial', 15), bd = 5, command=lambda: push_undo())
    p4DoubleCheckbutton = Checkbutton(doublingFrame, text= "Double " + p4Name + "?", variable = p4Double, font = ('Arial', 15), bd = 5, command=lambda: push_undo())

    submitDoublesButton = Button(doublingFrame, text = "Submit doubles", command = lambda: submitDoubles())


    ### Scoring widgets ###

    ## Trumps ##

    player1ScoreTrumpsLabel = Label(player1ScoreTrumpsFrame)
    player1ScoreTrumpsLabel.config(text = "How many tricks did " + p1Name + " get?", font = ('Arial', 15), bd = 5)

    player1ScoreTrumpsEntry = Entry(player1ScoreTrumpsFrame)
    player1ScoreTrumpsEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player2ScoreTrumpsLabel = Label(player2ScoreTrumpsFrame)
    player2ScoreTrumpsLabel.config(text = "How many tricks did " + p2Name + " get?", font = ('Arial', 15), bd = 5)

    player2ScoreTrumpsEntry = Entry(player2ScoreTrumpsFrame)
    player2ScoreTrumpsEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player3ScoreTrumpsLabel = Label(player3ScoreTrumpsFrame)
    player3ScoreTrumpsLabel.config(text = "How many tricks did " + p3Name + " get?", font = ('Arial', 15), bd = 5)

    player3ScoreTrumpsEntry = Entry(player3ScoreTrumpsFrame)
    player3ScoreTrumpsEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player4ScoreTrumpsLabel = Label(player4ScoreTrumpsFrame)
    player4ScoreTrumpsLabel.config(text = "How many tricks did " + p4Name + " get?", font = ('Arial', 15), bd = 5)

    player4ScoreTrumpsEntry = Entry(player4ScoreTrumpsFrame)
    player4ScoreTrumpsEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)

    submitTrumpsScoresButton = Button(scoringTrumpsFrame, 
                                      text = "Submit scores", 
                                      font = ('Arial', 15), 
                                      bg = 'lightgrey', 
                                      fg = 'black', 
                                      bd = 5, 
                                      command = lambda: checkTrumpsScore())

    ### Packing the trumps frame ###

    player1ScoreTrumpsLabel.grid(row=0, column=0)
    player1ScoreTrumpsEntry.grid(row=1, column=0)

    player2ScoreTrumpsLabel.grid(row=0, column=0)
    player2ScoreTrumpsEntry.grid(row=1, column=0)

    player3ScoreTrumpsLabel.grid(row=0, column=0)
    player3ScoreTrumpsEntry.grid(row=1, column=0)

    player4ScoreTrumpsLabel.grid(row=0, column=0)
    player4ScoreTrumpsEntry.grid(row=1, column=0)

    player1ScoreTrumpsFrame.grid(row=0, column=0)
    player2ScoreTrumpsFrame.grid(row=0, column=1)
    player3ScoreTrumpsFrame.grid(row=0, column=2)
    player4ScoreTrumpsFrame.grid(row=0, column=3)

    submitTrumpsScoresButton.grid(row=1, column=3, sticky='e')

    ## Hearts ## 

    player1ScoreHeartsLabel = Label(player1ScoreHeartsFrame)
    player1ScoreHeartsLabel.config(text = "How many points did " + p1Name + " get?", font = ('Arial', 15), bd = 5)

    player1ScoreHeartsEntry = Entry(player1ScoreHeartsFrame)
    player1ScoreHeartsEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)

    
    player2ScoreHeartsLabel = Label(player2ScoreHeartsFrame)
    player2ScoreHeartsLabel.config(text = "How many points did " + p2Name + " get?", font = ('Arial', 15), bd = 5)

    player2ScoreHeartsEntry = Entry(player2ScoreHeartsFrame)
    player2ScoreHeartsEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player3ScoreHeartsLabel = Label(player3ScoreHeartsFrame)
    player3ScoreHeartsLabel.config(text = "How many points did " + p3Name + " get?", font = ('Arial', 15), bd = 5)

    player3ScoreHeartsEntry = Entry(player3ScoreHeartsFrame)
    player3ScoreHeartsEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player4ScoreHeartsLabel = Label(player4ScoreHeartsFrame)
    player4ScoreHeartsLabel.config(text = "How many points did " + p4Name + " get?", font = ('Arial', 15), bd = 5)

    player4ScoreHeartsEntry = Entry(player4ScoreHeartsFrame)
    player4ScoreHeartsEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)

    submitHeartsScoresButton = Button(scoringHeartsFrame, 
                                      text = "Submit scores", 
                                      font = ('Arial', 15), 
                                      bg = 'lightgrey', 
                                      fg = 'black', 
                                      bd = 5, 
                                      command = lambda: checkHeartsScore())


    ### Packing the hearts frame ###

    player1ScoreHeartsLabel.grid(row=0, column=0)
    player1ScoreHeartsEntry.grid(row=1, column=0)

    player2ScoreHeartsLabel.grid(row=0, column=0)
    player2ScoreHeartsEntry.grid(row=1, column=0)

    player3ScoreHeartsLabel.grid(row=0, column=0)
    player3ScoreHeartsEntry.grid(row=1, column=0)

    player4ScoreHeartsLabel.grid(row=0, column=0)
    player4ScoreHeartsEntry.grid(row=1, column=0)

    player1ScoreHeartsFrame.grid(row=0, column=0)
    player2ScoreHeartsFrame.grid(row=0, column=1)
    player3ScoreHeartsFrame.grid(row=0, column=2)
    player4ScoreHeartsFrame.grid(row=0, column=3)

    submitHeartsScoresButton.grid(row=1, column=3, sticky='e')

    ## No last two ##

    global p1Penult, p1Final, p2Penult, p2Final, p3Penult, p3Final, p4Penult, p4Final

    p1Penult = IntVar()
    p1Final = IntVar()
    p2Penult = IntVar()
    p2Final = IntVar()
    p3Penult = IntVar()
    p3Final = IntVar()
    p4Penult = IntVar()
    p4Final = IntVar()

    player1ScorePenultCheckbutton = Checkbutton(player1ScoreNoLastTwoFrame, 
                                                text = "Did " + p1Name + " get the penultimate trick?", 
                                                var = p1Penult,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=1: (push_undo(), uncheckPenultButtons(i)))
    player1ScorePenultCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    player1ScoreFinalCheckbutton = Checkbutton(player1ScoreNoLastTwoFrame, 
                                                text = "Did " + p1Name + " get the final trick?",  
                                                var = p1Final,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=1: (push_undo(), uncheckFinalButtons(i)))
    player1ScoreFinalCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player2ScorePenultCheckbutton = Checkbutton(player2ScoreNoLastTwoFrame, 
                                                text = "Did " + p2Name + " get the penultimate trick?", 
                                                var = p2Penult,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=2: (push_undo(), uncheckPenultButtons(i)))
    player2ScorePenultCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    player2ScoreFinalCheckbutton = Checkbutton(player2ScoreNoLastTwoFrame, 
                                                text = "Did " + p2Name + " get the final trick?", 
                                                var = p2Final,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=2: (push_undo(), uncheckFinalButtons(i)))
    player2ScoreFinalCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player3ScorePenultCheckbutton = Checkbutton(player3ScoreNoLastTwoFrame, 
                                                text = "Did " + p3Name + " get the penultimate trick?",  
                                                var = p3Penult,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=3: (push_undo(), uncheckPenultButtons(i)))
    player3ScorePenultCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    player3ScoreFinalCheckbutton = Checkbutton(player3ScoreNoLastTwoFrame, 
                                                text = "Did " + p3Name + " get the final trick?", 
                                                var = p3Final,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=3: (push_undo(), uncheckFinalButtons(i)))
    player3ScoreFinalCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player4ScorePenultCheckbutton = Checkbutton(player4ScoreNoLastTwoFrame, 
                                                text = "Did " + p4Name + " get the penultimate trick?", 
                                                var = p4Penult,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=4: (push_undo(), uncheckPenultButtons(i)))
    player4ScorePenultCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    player4ScoreFinalCheckbutton = Checkbutton(player4ScoreNoLastTwoFrame, 
                                                text = "Did " + p4Name + " get the final trick?", 
                                                var = p4Final,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=4: (push_undo(), uncheckFinalButtons(i)))
    player4ScoreFinalCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    submitNoLastTwoScoresButton = Button(scoringNoLastTwoFrame, 
                                      text = "Submit scores", 
                                      font = ('Arial', 15), 
                                      bg = 'lightgrey', 
                                      fg = 'black', 
                                      bd = 5, 
                                      command = lambda: checkNoLastTwoScore())

    ### Packing the no last two frame ###

    player1ScorePenultCheckbutton.grid(row=0, column=0)
    player1ScoreFinalCheckbutton.grid(row=1, column=0)

    player2ScorePenultCheckbutton.grid(row=0, column=0)
    player2ScoreFinalCheckbutton.grid(row=1, column=0)

    player3ScorePenultCheckbutton.grid(row=0, column=0)
    player3ScoreFinalCheckbutton.grid(row=1, column=0)

    player4ScorePenultCheckbutton.grid(row=0, column=0)
    player4ScoreFinalCheckbutton.grid(row=1, column=0)

    player1ScoreNoLastTwoFrame.grid(row=0, column=0)
    player2ScoreNoLastTwoFrame.grid(row=0, column=1)
    player3ScoreNoLastTwoFrame.grid(row=0, column=2)
    player4ScoreNoLastTwoFrame.grid(row=0, column=3)

    submitNoLastTwoScoresButton.grid(row=1, column=3, sticky='e')

    ## Misére ##

    player1ScoreMiséreLabel = Label(player1ScoreMiséreFrame)
    player1ScoreMiséreLabel.config(text = "How many tricks did " + p1Name + " get?", font = ('Arial', 15), bd = 5)

    player1ScoreMiséreEntry = Entry(player1ScoreMiséreFrame)
    player1ScoreMiséreEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player2ScoreMiséreLabel = Label(player2ScoreMiséreFrame)
    player2ScoreMiséreLabel.config(text = "How many tricks did " + p2Name + " get?", font = ('Arial', 15), bd = 5)

    player2ScoreMiséreEntry = Entry(player2ScoreMiséreFrame)
    player2ScoreMiséreEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player3ScoreMiséreLabel = Label(player3ScoreMiséreFrame)
    player3ScoreMiséreLabel.config(text = "How many tricks did " + p3Name + " get?", font = ('Arial', 15), bd = 5)

    player3ScoreMiséreEntry = Entry(player3ScoreMiséreFrame)
    player3ScoreMiséreEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player4ScoreMiséreLabel = Label(player4ScoreMiséreFrame)
    player4ScoreMiséreLabel.config(text = "How many tricks did " + p4Name + " get?", font = ('Arial', 15), bd = 5)

    player4ScoreMiséreEntry = Entry(player4ScoreMiséreFrame)
    player4ScoreMiséreEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)

    submitMiséreScoresButton = Button(scoringMiséreFrame, 
                                      text = "Submit scores", 
                                      font = ('Arial', 15), 
                                      bg = 'lightgrey', 
                                      fg = 'black', 
                                      bd = 5, 
                                      command = lambda: checkMiséreScore())

    ### Packing the misére frame ###

    player1ScoreMiséreLabel.grid(row=0, column=0)
    player1ScoreMiséreEntry.grid(row=1, column=0)

    player2ScoreMiséreLabel.grid(row=0, column=0)
    player2ScoreMiséreEntry.grid(row=1, column=0)

    player3ScoreMiséreLabel.grid(row=0, column=0)
    player3ScoreMiséreEntry.grid(row=1, column=0)

    player4ScoreMiséreLabel.grid(row=0, column=0)
    player4ScoreMiséreEntry.grid(row=1, column=0)

    player1ScoreMiséreFrame.grid(row=0, column=0)
    player2ScoreMiséreFrame.grid(row=0, column=1)
    player3ScoreMiséreFrame.grid(row=0, column=2)
    player4ScoreMiséreFrame.grid(row=0, column=3)

    submitMiséreScoresButton.grid(row=1, column=3, sticky='e')

    ## Queens ##

    player1ScoreQueensLabel = Label(player1ScoreQueensFrame)
    player1ScoreQueensLabel.config(text = "How many queens did " + p1Name + " get?", font = ('Arial', 15), bd = 5)

    player1ScoreQueensEntry = Entry(player1ScoreQueensFrame)
    player1ScoreQueensEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player2ScoreQueensLabel = Label(player2ScoreQueensFrame)
    player2ScoreQueensLabel.config(text = "How many queens did " + p2Name + " get?", font = ('Arial', 15), bd = 5)

    player2ScoreQueensEntry = Entry(player2ScoreQueensFrame)
    player2ScoreQueensEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player3ScoreQueensLabel = Label(player3ScoreQueensFrame)
    player3ScoreQueensLabel.config(text = "How many queens did " + p3Name + " get?", font = ('Arial', 15), bd = 5)

    player3ScoreQueensEntry = Entry(player3ScoreQueensFrame)
    player3ScoreQueensEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)


    player4ScoreQueensLabel = Label(player4ScoreQueensFrame)
    player4ScoreQueensLabel.config(text = "How many queens did " + p4Name + " get?", font = ('Arial', 15), bd = 5)

    player4ScoreQueensEntry = Entry(player4ScoreQueensFrame)
    player4ScoreQueensEntry.config(font = ('Arial', 20), bg = 'lightgrey', fg = 'black', bd = 5)

    submitQueensScoresButton = Button(scoringQueensFrame, 
                                      text = "Submit scores", 
                                      font = ('Arial', 15), 
                                      bg = 'lightgrey', 
                                      fg = 'black', 
                                      bd = 5, 
                                      command = lambda: checkQueensScore())

    ### Packing the queens frame ###

    player1ScoreQueensLabel.grid(row=0, column=0)
    player1ScoreQueensEntry.grid(row=1, column=0)

    player2ScoreQueensLabel.grid(row=0, column=0)
    player2ScoreQueensEntry.grid(row=1, column=0)

    player3ScoreQueensLabel.grid(row=0, column=0)
    player3ScoreQueensEntry.grid(row=1, column=0)

    player4ScoreQueensLabel.grid(row=0, column=0)
    player4ScoreQueensEntry.grid(row=1, column=0)

    player1ScoreQueensFrame.grid(row=0, column=0)
    player2ScoreQueensFrame.grid(row=0, column=1)
    player3ScoreQueensFrame.grid(row=0, column=2)
    player4ScoreQueensFrame.grid(row=0, column=3)

    submitQueensScoresButton.grid(row=1, column=3, sticky='e')

    ## King of hearts ## 

    global p1King, p2King, p3King, p4King

    p1King = IntVar()
    p2King = IntVar()
    p3King = IntVar()
    p4King = IntVar()

    player1ScoreKingCheckbutton = Checkbutton(player1ScoreKingOfHeartsFrame, 
                                                text = "Did " + p1Name + " get the king of hearts?",  
                                                var = p1King,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=1: (push_undo(), uncheckKingButtons(i)))
    player1ScoreKingCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player2ScoreKingCheckbutton = Checkbutton(player2ScoreKingOfHeartsFrame, 
                                                text = "Did " + p2Name + " get the king of hearts?", 
                                                var = p2King,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=2: (push_undo(), uncheckKingButtons(i)))
    player2ScoreKingCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player3ScoreKingCheckbutton = Checkbutton(player3ScoreKingOfHeartsFrame, 
                                                text = "Did " + p3Name + " get the king of hearts?", 
                                                var = p3King,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=3: (push_undo(), uncheckKingButtons(i)))
    player3ScoreKingCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player4ScoreKingCheckbutton = Checkbutton(player4ScoreKingOfHeartsFrame, 
                                                text = "Did " + p4Name + " get the king of hearts?", 
                                                var = p4King,
                                                indicatoron=False,
                                                image = comp.unchecked,
                                                selectimage = comp.checked,
                                                compound = "bottom",
                                                command = lambda i=4: (push_undo(), uncheckKingButtons(i)))
    player4ScoreKingCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    submitKingOfHeartsScoresButton = Button(scoringKingOfHeartsFrame, 
                                      text = "Submit scores", 
                                      font = ('Arial', 15), 
                                      bg = 'lightgrey', 
                                      fg = 'black', 
                                      bd = 5, 
                                      command = lambda: checkKingOfHeartsScore())

    ### Packing the king of Hearts frame ###

    # Arrange king-of-hearts checkbuttons in a row
    player1ScoreKingCheckbutton.grid(row=0, column=0, pady=4)
    player2ScoreKingCheckbutton.grid(row=0, column=1, pady=4)
    player3ScoreKingCheckbutton.grid(row=0, column=2, pady=4)
    player4ScoreKingCheckbutton.grid(row=0, column=3, pady=4)

    player1ScoreKingOfHeartsFrame.grid(row=0, column=0)
    player2ScoreKingOfHeartsFrame.grid(row=0, column=1)
    player3ScoreKingOfHeartsFrame.grid(row=0, column=2)
    player4ScoreKingOfHeartsFrame.grid(row=0, column=3)

    submitKingOfHeartsScoresButton.grid(row=1, column=3, sticky='e')

    ### End of game widgets ###

    congratulationsLabel = Label(endBarbuGameFrame, 
                                 text = "",
                                 font = ("Arial", 30, "bold"),
                                 fg = "red")
    congraturlatoryImageLabel = Label(endBarbuGameFrame, image = comp.congratulatoryImage)
    
    returnToGamesMenuButton = Button(endBarbuGameFrame, text = "Return to games menu", command = lambda: returnToGameMenu())

    ### Packing ###

    congratulationsLabel.grid(row=0, column=0)
    congraturlatoryImageLabel.grid(row=1, column=0)
    returnToGamesMenuButton.grid(row=2, column=0)

    # Place the label and confirm button inside the upper choices frame using grid
    remainingChoicesLabel.grid(row=0, column=0, sticky='w')
    confirmRoundChoiceButton.grid(row=0, column=5, sticky='e')

    # upperChoicesFrame and round buttons already arranged earlier

    p1DoubleCheckbutton.grid(row=3, column=0)
    p2DoubleCheckbutton.grid(row=3, column=1)
    p3DoubleCheckbutton.grid(row=3, column=2)
    p4DoubleCheckbutton.grid(row=3, column=3)

    submitDoublesButton.grid(row=3, column=5, sticky='e')

    startBarbuRoundButton.grid(row=4, column=0, columnspan=5)
    backButton.grid(row=4, column=5, sticky='e')

    scoreboardFrame.grid(row = 0, column=0, sticky='n') # Level 2

    barbuGameFrame.grid(row=1, column=1) # Level 1 on root window

    # Show initial splash frame and capture the initial game state for undo
    barbuSplashScreen()
    undo_stack.append(save_snapshot())
    try:
        backButton.config(state=DISABLED)
    except Exception:
        pass