from tkinter import *
import pandas as pd
import os
from datetime import datetime

window = Tk() # Parent window for whole game
window.geometry("1920x1080")

### Image Declaration ###

heartsImage = PhotoImage(file='images//heartsGame.png') 
forecastImage = PhotoImage(file='images//forecast.png') 
soloImage = PhotoImage(file='images//solo.png') 
barbuImage = PhotoImage(file='images//barbu2.png') 
pokerImage = PhotoImage(file='images//poker.png') 
tImage = PhotoImage(file='images//trumps.png') 
twoImage = PhotoImage(file='images//noLastTwo.png') 
hImage = PhotoImage(file='images//hearts.png') 
mImage = PhotoImage(file='images//misére.png') 
qImage = PhotoImage(file='images//queens.png') 
kImage = PhotoImage(file='images//kingOfHearts.png') 
tImageX = PhotoImage(file='images//trumpsX.png') 
twoImageX = PhotoImage(file='images//noLastTwoX.png') 
hImageX = PhotoImage(file='images//heartsX.png') 
mImageX = PhotoImage(file='images//miséreX.png') 
qImageX = PhotoImage(file='images//queensX.png') 
kImageX = PhotoImage(file='images//kingOfHeartsX.png')
congratulatoryImage = PhotoImage(file='images//congratulatoryImage.png')
backgroundImage = PhotoImage(file='images//background.png')
checked = PhotoImage(file="images//checked.png")
unchecked = PhotoImage(file="images//unchecked.png")

# Background image
backgroundLabel = Label(window, image=backgroundImage)
backgroundLabel.place(x=0, y=0, relwidth=1, relheight=1)


def chooseGame():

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
            barbuNameEntry()
        elif (game == "Poker"):
            poker()
        else:
            print("Error in startGame function") # Should never print

    gameChoice = Frame(window, bg="#6aa5f8", bd=3, relief="ridge") # Parent frame for chooseGame menu

    gameChoiceLabel = Label(gameChoice, text = "Choose the game you would like to play:", font = ("Calibri", 20, "bold"), bg="#2596be", bd=3, relief="ridge")

    confirmGameChoiceButton = Button(gameChoice, 
                                    text = "Choose a game", 
                                    fg = "grey", 
                                    state = "disabled", 
                                    command = lambda: startGame(game), 
                                    bg="#f45151", 
                                    bd=3, 
                                    relief="ridge")

    ### Game buttons ###

    heartsButton = Button(gameChoice, image = heartsImage, command = lambda: confirm("Hearts"))
    forecastButton = Button(gameChoice, image = forecastImage, command = lambda: confirm("Forecast"))
    soloButton = Button(gameChoice, image = soloImage, command = lambda: confirm("Solo"))
    barbuButton = Button(gameChoice, image = barbuImage, command = lambda: confirm("Barbu"))
    pokerButton = Button(gameChoice, image = pokerImage, command = lambda: confirm("Poker"))
    

    ### Packing ###

    gameChoiceLabel.pack(side = TOP)                # Level 2
    confirmGameChoiceButton.pack(side = BOTTOM)
    heartsButton.pack(side = LEFT)
    forecastButton.pack(side = LEFT)
    soloButton.pack(side = LEFT)
    barbuButton.pack(side = LEFT)
    pokerButton.pack(side = LEFT)

    gameChoice.pack()                               # Level 1

def hearts():
    print("Have not yet written the code for hearts (:")

def forecast():
    print("Have not yet written the code for forecast (:")

def solo():
    print("Have not yet written the code for solo (:")

def barbuNameEntry(): # First Barbu Function
    
    def submitNames():
        global p1Name, p2Name, p3Name, p4Name
        p1Name = player1Entry.get()
        p2Name = player2Entry.get()
        p3Name = player3Entry.get()
        p4Name = player4Entry.get()
        if (p1Name == "" or p2Name == "" or p3Name == "" or p4Name == "" or 
            p1Name == p2Name or p1Name == p3Name or p1Name == p4Name or 
            p2Name == p3Name or p2Name == p4Name or p3Name == p4Name):
            # Put error message window thingy here
            print("Not accepted")
        else:
            barbuNameFrame.destroy()
            barbuGame()

    barbuNameFrame = Frame(window, bg="#2596be", bd=3, relief="ridge") # Parent frame for name entry screen

    namesLabel = Label(barbuNameFrame, text = "Enter the player names:", font = ("Calibri", 20, "bold"), bg="#ae7de0", bd=3, relief="ridge")

    submitNamesButton = Button(barbuNameFrame, text = "Submit names", font = ('Arial', 20), bg="#ae7de0", bd=3, relief="ridge", command = lambda: submitNames())
    
    player1NameFrame = Frame(barbuNameFrame, bg="#ae7de0", bd=3, relief="ridge")
    player2NameFrame = Frame(barbuNameFrame, bg="#ae7de0", bd=3, relief="ridge")
    player3NameFrame = Frame(barbuNameFrame, bg="#ae7de0", bd=3, relief="ridge")
    player4NameFrame = Frame(barbuNameFrame, bg="#ae7de0", bd=3, relief="ridge")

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

    ### Packing ###

    player1Label.pack(side = TOP)       # Level 3
    player1Entry.pack(side = BOTTOM)
    player2Label.pack(side = TOP)
    player2Entry.pack(side = BOTTOM)
    player3Label.pack(side = TOP)
    player3Entry.pack(side = BOTTOM)
    player4Label.pack(side = TOP)
    player4Entry.pack(side = BOTTOM)

    namesLabel.pack(side = TOP)         # Level 2
    player1NameFrame.pack(side = LEFT) 
    player2NameFrame.pack(side = LEFT)
    player3NameFrame.pack(side = LEFT)
    player4NameFrame.pack(side = LEFT)
    submitNamesButton.pack(side = TOP) 

    barbuNameFrame.pack()               # Level 1

def barbuGame(): # Second Barbu Function

    ### Functions ###

    def resetSunkenRoundButtons():
        tButton.config(relief = RAISED)
        hButton.config(relief = RAISED)
        twoButton.config(relief = RAISED)
        mButton.config(relief = RAISED)
        qButton.config(relief = RAISED)
        kButton.config(relief = RAISED)

    def confirmRound(round):
        global currentRound
        currentRound = round
        resetSunkenRoundButtons()
        confirmRoundChoiceButton.config(state = ACTIVE)
        if (round == "Trumps"):
            tButton.config(relief = SUNKEN)
        elif (round == "Hearts"):
            hButton.config(relief = SUNKEN)
        elif (round == "No Last 2"):
            twoButton.config(relief = SUNKEN)
        elif (round == "Misére"):
            mButton.config(relief = SUNKEN)
        elif (round == "Queens"):
            qButton.config(relief = SUNKEN)
        elif (round == "King of Hearts"):
            kButton.config(relief = SUNKEN)
        else:
            print("Error in confirmRound function") # Should never be reached  

    def barbuSplashScreen():
        tButton.config(state = ACTIVE, image = tImage) 
        hButton.config(state = ACTIVE, image = hImage) 
        twoButton.config(state = ACTIVE, image = twoImage) 
        mButton.config(state = ACTIVE, image = mImage) 
        qButton.config(state = ACTIVE, image = qImage) 
        kButton.config(state = ACTIVE, image = kImage) 

        for i in range (0,4):
            playerObjects[i].doubles = 0
            playerNameLabels[i].config(fg = "black")
        playerNameLabels[barbuIndex].config(fg = "purple")
    
        startBarbuRoundButton.config(text = "Start Barbu round for " + players[barbuIndex])
        remainingChoicesLabel.config(text = "Player " + players[barbuIndex] + ", choose a round from the remaining options:")

        barbuSplashFrame.pack(side = BOTTOM)

    def roundSelect(barbu):
        barbuSplashFrame.pack_forget()
        global barbuIndex
        global roundsRemaining
        roundsRemaining = 6
        if "T" not in barbu.remainingRounds:
            tButton.config(state = DISABLED, image = tImageX)
            roundsRemaining -= 1
        if "H" not in barbu.remainingRounds:
            hButton.config(state = DISABLED, image = hImageX)
            roundsRemaining -= 1 
        if "2" not in barbu.remainingRounds:
            twoButton.config(state = DISABLED, image = twoImageX) 
            roundsRemaining -= 1
        if "M" not in barbu.remainingRounds:
            mButton.config(state = DISABLED, image = mImageX) 
            roundsRemaining -= 1
        if "Q" not in barbu.remainingRounds:
            qButton.config(state = DISABLED, image = qImageX) 
            roundsRemaining -= 1
        if "K" not in barbu.remainingRounds:
            kButton.config(state = DISABLED, image = kImageX) 
            roundsRemaining -= 1 
        if barbu.remainingRounds == []:
            if barbuIndex == 3:
                ### End of the Barbu game, need to find the winner, display the congratulations screen, and store the game data in the csv file ###
                writeGameData()
                endBarbuGame()
            else:
                barbuIndex += 1
                barbuSplashScreen()
        else:
            global doublerIndex
            doublerIndex = (barbuIndex + 1) % 4 
            global doubles
            doubles = [[], [], [], []]
            roundChoice.pack(side = LEFT)

    def doublingBids():
        currentRoundLabel.config(text = "Current round: " + currentRound) # Displays the current round

        roundChoice.pack_forget() # Hides the round choice frame

        resetDoublingCheckbuttons((barbuIndex + 1) % 4) # Starts the doubling with the player to the left of the Barbu (to the right in terms of the scoreboard)
                                                        # Displays active double buttons for all players except the active doubler

        doublingFrame.pack(side = BOTTOM) # Displays the doubling frame      

    def submitDoubles():
        global barbuIndex
        global doublerIndex
        global doubles

        if barbuIndex == doublerIndex:
            doublingFrame.pack_forget()

            if doubles [0][barbuIndex] == 1:
                playerObjects[0].doubles += 1
            if doubles [1][barbuIndex] == 1:
                playerObjects[1].doubles += 1
            if doubles [2][barbuIndex] == 1:
                playerObjects[2].doubles += 1
            if doubles [3][barbuIndex] == 1:
                playerObjects[3].doubles += 1

            scoringFunction()
        
        doubles[doublerIndex] = [p1Double.get(), p2Double.get(), p3Double.get(), p4Double.get()]
        doublerIndex = (doublerIndex + 1) % 4

        if doublerIndex == barbuIndex:
            redoublingBids()
        else:
            resetDoublingCheckbuttons(doublerIndex)

    def redoublingBids():
        resetDoublingCheckbuttons(barbuIndex)

        global doubles 
        doubles[barbuIndex] = [0, 0, 0, 0]

        if doubles[0][barbuIndex] == 0:
            p1DoubleCheckbutton.config(state = DISABLED, indicatoron=False, compound = "bottom", image=unchecked, selectimage=checked)
        if doubles[1][barbuIndex] == 0:
            p2DoubleCheckbutton.config(state = DISABLED, indicatoron=False, compound = "bottom", image=unchecked, selectimage=checked)
        if doubles[2][barbuIndex] == 0:
            p3DoubleCheckbutton.config(state = DISABLED, indicatoron=False, compound = "bottom", image=unchecked, selectimage=checked)
        if doubles[3][barbuIndex] == 0:
            p4DoubleCheckbutton.config(state = DISABLED, indicatoron=False, compound = "bottom", image=unchecked, selectimage=checked)

    def resetDoublingCheckbuttons(doublerIndex):
        p1Double.set(0)
        p2Double.set(0)
        p3Double.set(0)
        p4Double.set(0)
        p1DoubleCheckbutton.config(state = ACTIVE, indicatoron=False, compound = "bottom", image=unchecked, selectimage=checked)
        p2DoubleCheckbutton.config(state = ACTIVE, indicatoron=False, compound = "bottom", image=unchecked, selectimage=checked)
        p3DoubleCheckbutton.config(state = ACTIVE, indicatoron=False, compound = "bottom", image=unchecked, selectimage=checked)
        p4DoubleCheckbutton.config(state = ACTIVE, indicatoron=False, compound = "bottom", image=unchecked, selectimage=checked)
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
        scoringTrumpsFrame.pack()
        # Need 4 entries for each player to input the amount of tricks they got
        # The submit button should only appear once the number of tricks adds to 13

    def checkTrumpsScore():
        global barbuIndex

        p1ScoreTemp = int(player1ScoreTrumpsEntry.get()) * 5
        p2ScoreTemp = int(player2ScoreTrumpsEntry.get()) * 5
        p3ScoreTemp = int(player3ScoreTrumpsEntry.get()) * 5
        p4ScoreTemp = int(player4ScoreTrumpsEntry.get()) * 5

        tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

        if sum(tempScores) == 65:
            player1ScoreTrumpsEntry.delete(0, "end")
            player2ScoreTrumpsEntry.delete(0, "end")
            player3ScoreTrumpsEntry.delete(0, "end")
            player4ScoreTrumpsEntry.delete(0, "end")

            scoringTrumpsFrame.pack_forget()

            updateScores(tempScores)

            playerObjects[barbuIndex].remainingRounds.remove("T")

            roundSelect(playerObjects[barbuIndex])
        else:
            pass # Pop-up window that displays error that the scores don't add up

    def scoreHearts():
        scoringHeartsFrame.pack()

    def checkHeartsScore():
        global barbuIndex

        p1ScoreTemp = int(player1ScoreHeartsEntry.get()) * -1
        p2ScoreTemp = int(player2ScoreHeartsEntry.get()) * -1
        p3ScoreTemp = int(player3ScoreHeartsEntry.get()) * -1
        p4ScoreTemp = int(player4ScoreHeartsEntry.get()) * -1

        tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

        if sum(tempScores) == -30:
            player1ScoreHeartsEntry.delete(0, "end")
            player2ScoreHeartsEntry.delete(0, "end")
            player3ScoreHeartsEntry.delete(0, "end")
            player4ScoreHeartsEntry.delete(0, "end")

            scoringHeartsFrame.pack_forget()

            updateScores(tempScores)

            playerObjects[barbuIndex].remainingRounds.remove("H")

            roundSelect(playerObjects[barbuIndex])
        else:
            pass # Pop-up window that displays error that the scores don't add up

    def scoreNoLastTwo():
        scoringNoLastTwoFrame.pack()

    def checkNoLastTwoScore():
        global barbuIndex, p1Penult, p2Penult, p3Penult, p4Penult, p1Final, p2Final, p3Final, p4Final

        p1ScoreTemp = (int(p1Penult.get()) * -10) + (int(p1Final.get()) * -20)
        p2ScoreTemp = (int(p2Penult.get()) * -10) + (int(p2Final.get()) * -20)
        p3ScoreTemp = (int(p3Penult.get()) * -10) + (int(p3Final.get()) * -20)
        p4ScoreTemp = (int(p4Penult.get()) * -10) + (int(p4Final.get()) * -20)

        tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

        if sum(tempScores) == -30:
            p1Penult.set(0)
            p2Penult.set(0)
            p3Penult.set(0)
            p4Penult.set(0)
            p1Final.set(0)
            p2Final.set(0)
            p3Final.set(0)
            p4Final.set(0)

            scoringNoLastTwoFrame.pack_forget()

            updateScores(tempScores)

            playerObjects[barbuIndex].remainingRounds.remove("2")

            roundSelect(playerObjects[barbuIndex])
        else:
            pass # Pop-up window that displays error that the scores don't add up
        # Need 8 buttons, two for each player, one being for the penultimate trick, one being for the final trick
        # Once one button is pressed, it should indent like the round choice. The submit button should only appear once 2 buttons are pressed

    def scoreMisére():
        scoringMiséreFrame.pack()
        # Need 4 entries for each player to input the amount of tricks they got
        # The submit button should only appear once the number of tricks adds to 13

        pass

    def checkMiséreScore():
        global barbuIndex

        p1ScoreTemp = int(player1ScoreMiséreEntry.get()) * -2
        p2ScoreTemp = int(player2ScoreMiséreEntry.get()) * -2
        p3ScoreTemp = int(player3ScoreMiséreEntry.get()) * -2
        p4ScoreTemp = int(player4ScoreMiséreEntry.get()) * -2

        tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

        if sum(tempScores) == -26:
            player1ScoreMiséreEntry.delete(0, "end")
            player2ScoreMiséreEntry.delete(0, "end")
            player3ScoreMiséreEntry.delete(0, "end")
            player4ScoreMiséreEntry.delete(0, "end")

            scoringMiséreFrame.pack_forget()

            updateScores(tempScores)

            playerObjects[barbuIndex].remainingRounds.remove("M")

            roundSelect(playerObjects[barbuIndex])
        else:
            pass # Pop-up window that displays error that the scores don't add up

    def scoreQueens():
        scoringQueensFrame.pack()
        # Need 4 entries for each player to input the amount of queens they got
        # The submit button should only appear once the number of queens adds to 24
        
        pass

    def checkQueensScore():
        global barbuIndex

        p1ScoreTemp = int(player1ScoreQueensEntry.get()) * -6
        p2ScoreTemp = int(player2ScoreQueensEntry.get()) * -6
        p3ScoreTemp = int(player3ScoreQueensEntry.get()) * -6
        p4ScoreTemp = int(player4ScoreQueensEntry.get()) * -6

        tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

        if sum(tempScores) == -24:
            player1ScoreQueensEntry.delete(0, "end")
            player2ScoreQueensEntry.delete(0, "end")
            player3ScoreQueensEntry.delete(0, "end")
            player4ScoreQueensEntry.delete(0, "end")

            scoringQueensFrame.pack_forget()

            updateScores(tempScores)

            playerObjects[barbuIndex].remainingRounds.remove("Q")

            roundSelect(playerObjects[barbuIndex])
        else:
            pass # Pop-up window that displays error that the scores don't add up

    def scoreKingOfHearts():
        scoringKingOfHeartsFrame.pack()
        # Need 4 checkbuttons, where only one can be selected at a time. Submit button should only appear once a checkbutton is selected. 

        pass

    def checkKingOfHeartsScore():
        global barbuIndex, p1King, p2King, p3King, p4King

        p1ScoreTemp = int(p1King.get()) * -20
        p2ScoreTemp = int(p2King.get()) * -20
        p3ScoreTemp = int(p3King.get()) * -20
        p4ScoreTemp = int(p4King.get()) * -20

        tempScores = [p1ScoreTemp, p2ScoreTemp, p3ScoreTemp, p4ScoreTemp]

        if sum(tempScores) == -20:
            p1King.set(0)
            p2King.set(0)
            p3King.set(0)
            p4King.set(0)

            scoringKingOfHeartsFrame.pack_forget()

            updateScores(tempScores)

            playerObjects[barbuIndex].remainingRounds.remove("K")

            roundSelect(playerObjects[barbuIndex])
        else:
            pass # Pop-up window that displays error that the scores don't add up

    def updateScores(tempScores):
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
        endBarbuGameFrame.pack(side = BOTTOM)

    def returnToGameMenu():
        barbuGameFrame.destroy()
        chooseGame()

    def storeGameData(tempScores):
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

    ### Frames ###

    # Level 1

    barbuGameFrame = Frame(window) # Parent frame for barbuGame function

    # Level 2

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

    # Level 3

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

    #####################################################

    class Player:
        pass

    players = [p1Name, p2Name, p3Name, p4Name]

    global barbuIndex
    barbuIndex = 0

    global doublerIndex
    doublerIndex = 1

    playerNameLabels = []
    playerScoreLabels = []

    playerObjects = []

    global doubles
    doubles = [[],[],[],[]]

    for name in players:
        player = Player()
        player.name = name

        player.score = 0
        player.remainingRounds = ["T", "2", "H", "M", "Q", "K"]
        player.doubles = 0
        
        playerObjects.append(player)

        playerFrame = Frame(scoreboardFrame)

        nameLabel = Label(playerFrame, text = player.name, font = ("Aptos", 30, "bold"), fg = "black")
        scoreLabel = Label(playerFrame, text = player.score, font = ("Aptos", 30, "bold"), fg = "black")

        playerNameLabels.append(nameLabel)
        playerScoreLabels.append(scoreLabel)

        ### Internal packing for scoreboard ###

        nameLabel.pack(side = TOP)
        scoreLabel.pack(side = BOTTOM)
        
        playerFrame.pack(side = LEFT)

    playerNameLabels[0].config(fg = "purple")
    

    ### Round selection widgets ### 

    startBarbuRoundButton = Button(barbuSplashFrame, text = "Start Barbu round for " + players[barbuIndex], font = ("Aptos", 30), fg = "black", command = lambda: roundSelect(playerObjects[barbuIndex]))

    remainingChoicesLabel = Label(upperChoicesFrame, text = "Player " + players[barbuIndex] + ", choose a round from the remaining options:", font = ("Aptos", 30), fg = "black")

    confirmRoundChoiceButton = Button(upperChoicesFrame, text = "Confirm round choice", font = ("Aptos", 20, "bold"), fg = "black", state = DISABLED, command = lambda: doublingBids())

    tButton = Button(roundChoice, image = tImage, relief = RAISED, command = lambda: confirmRound("Trumps"))
    hButton = Button(roundChoice, image = hImage, relief = RAISED, command = lambda: confirmRound("Hearts"))
    twoButton = Button(roundChoice, image = twoImage, relief = RAISED, command = lambda: confirmRound("No Last 2"))
    mButton = Button(roundChoice, image = mImage, relief = RAISED, command = lambda: confirmRound("Misére"))
    qButton = Button(roundChoice, image = qImage, relief = RAISED, command = lambda: confirmRound("Queens"))
    kButton = Button(roundChoice, image = kImage, relief = RAISED, command = lambda: confirmRound("King of Hearts"))


    ### Doubling widgets ###

    currentRoundLabel = Label(doublingFrame, text = "", font = ("Aptos", 15), fg = "black")
    currentRoundLabel.pack(side = LEFT)

    p1Double = IntVar()
    p2Double = IntVar()
    p3Double = IntVar()
    p4Double = IntVar()

    p1DoubleCheckbutton = Checkbutton(doublingFrame, text= "Double " + p1Name + "?", variable = p1Double, font = ('Arial', 15), bd = 5)
    p2DoubleCheckbutton = Checkbutton(doublingFrame, text= "Double " + p2Name + "?", variable = p2Double, font = ('Arial', 15), bd = 5)
    p3DoubleCheckbutton = Checkbutton(doublingFrame, text= "Double " + p3Name + "?", variable = p3Double, font = ('Arial', 15), bd = 5)
    p4DoubleCheckbutton = Checkbutton(doublingFrame, text= "Double " + p4Name + "?", variable = p4Double, font = ('Arial', 15), bd = 5)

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

    player1ScoreTrumpsLabel.pack(side = TOP)
    player1ScoreTrumpsEntry.pack(side = BOTTOM)
    
    player2ScoreTrumpsLabel.pack(side = TOP)
    player2ScoreTrumpsEntry.pack(side = BOTTOM)
    
    player3ScoreTrumpsLabel.pack(side = TOP)
    player3ScoreTrumpsEntry.pack(side = BOTTOM)
    
    player4ScoreTrumpsLabel.pack(side = TOP)
    player4ScoreTrumpsEntry.pack(side = BOTTOM)

    player1ScoreTrumpsFrame.pack(side = LEFT)
    player2ScoreTrumpsFrame.pack(side = LEFT)
    player3ScoreTrumpsFrame.pack(side = LEFT)
    player4ScoreTrumpsFrame.pack(side = LEFT)

    submitTrumpsScoresButton.pack(side = RIGHT)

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

    player1ScoreHeartsLabel.pack(side = TOP)
    player1ScoreHeartsEntry.pack(side = BOTTOM)
    
    player2ScoreHeartsLabel.pack(side = TOP)
    player2ScoreHeartsEntry.pack(side = BOTTOM)
    
    player3ScoreHeartsLabel.pack(side = TOP)
    player3ScoreHeartsEntry.pack(side = BOTTOM)
    
    player4ScoreHeartsLabel.pack(side = TOP)
    player4ScoreHeartsEntry.pack(side = BOTTOM)

    player1ScoreHeartsFrame.pack(side = LEFT)
    player2ScoreHeartsFrame.pack(side = LEFT)
    player3ScoreHeartsFrame.pack(side = LEFT)
    player4ScoreHeartsFrame.pack(side = LEFT)

    submitHeartsScoresButton.pack(side = RIGHT)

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
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckPenultButtons(1))
    player1ScorePenultCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    player1ScoreFinalCheckbutton = Checkbutton(player1ScoreNoLastTwoFrame, 
                                                text = "Did " + p1Name + " get the final trick?",  
                                                var = p1Final,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckFinalButtons(1))
    player1ScoreFinalCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player2ScorePenultCheckbutton = Checkbutton(player2ScoreNoLastTwoFrame, 
                                                text = "Did " + p2Name + " get the penultimate trick?", 
                                                var = p2Penult,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckPenultButtons(2))
    player2ScorePenultCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    player2ScoreFinalCheckbutton = Checkbutton(player2ScoreNoLastTwoFrame, 
                                                text = "Did " + p2Name + " get the final trick?", 
                                                var = p2Final,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckFinalButtons(2))
    player2ScoreFinalCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player3ScorePenultCheckbutton = Checkbutton(player3ScoreNoLastTwoFrame, 
                                                text = "Did " + p3Name + " get the penultimate trick?",  
                                                var = p3Penult,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckPenultButtons(3))
    player3ScorePenultCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    player3ScoreFinalCheckbutton = Checkbutton(player3ScoreNoLastTwoFrame, 
                                                text = "Did " + p3Name + " get the final trick?", 
                                                var = p3Final,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",                                           command = uncheckFinalButtons(3))
    player3ScoreFinalCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player4ScorePenultCheckbutton = Checkbutton(player4ScoreNoLastTwoFrame, 
                                                text = "Did " + p4Name + " get the penultimate trick?", 
                                                var = p4Penult,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckPenultButtons(4))
    player4ScorePenultCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    player4ScoreFinalCheckbutton = Checkbutton(player4ScoreNoLastTwoFrame, 
                                                text = "Did " + p4Name + " get the final trick?", 
                                                var = p4Final,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckFinalButtons(4))
    player4ScoreFinalCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    submitNoLastTwoScoresButton = Button(scoringNoLastTwoFrame, 
                                      text = "Submit scores", 
                                      font = ('Arial', 15), 
                                      bg = 'lightgrey', 
                                      fg = 'black', 
                                      bd = 5, 
                                      command = lambda: checkNoLastTwoScore())

    ### Packing the no last two frame ###

    player1ScorePenultCheckbutton.pack(side = TOP)
    player1ScoreFinalCheckbutton.pack(side = BOTTOM)
    
    player2ScorePenultCheckbutton.pack(side = TOP)
    player2ScoreFinalCheckbutton.pack(side = BOTTOM)
    
    player3ScorePenultCheckbutton.pack(side = TOP)
    player3ScoreFinalCheckbutton.pack(side = BOTTOM)
    
    player4ScorePenultCheckbutton.pack(side = TOP)
    player4ScoreFinalCheckbutton.pack(side = BOTTOM)

    player1ScoreNoLastTwoFrame.pack(side = LEFT)
    player2ScoreNoLastTwoFrame.pack(side = LEFT)
    player3ScoreNoLastTwoFrame.pack(side = LEFT)
    player4ScoreNoLastTwoFrame.pack(side = LEFT)

    submitNoLastTwoScoresButton.pack(side = RIGHT)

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

    player1ScoreMiséreLabel.pack(side = TOP)
    player1ScoreMiséreEntry.pack(side = BOTTOM)
    
    player2ScoreMiséreLabel.pack(side = TOP)
    player2ScoreMiséreEntry.pack(side = BOTTOM)
    
    player3ScoreMiséreLabel.pack(side = TOP)
    player3ScoreMiséreEntry.pack(side = BOTTOM)
    
    player4ScoreMiséreLabel.pack(side = TOP)
    player4ScoreMiséreEntry.pack(side = BOTTOM)

    player1ScoreMiséreFrame.pack(side = LEFT)
    player2ScoreMiséreFrame.pack(side = LEFT)
    player3ScoreMiséreFrame.pack(side = LEFT)
    player4ScoreMiséreFrame.pack(side = LEFT)

    submitMiséreScoresButton.pack(side = RIGHT)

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

    player1ScoreQueensLabel.pack(side = TOP)
    player1ScoreQueensEntry.pack(side = BOTTOM)
    
    player2ScoreQueensLabel.pack(side = TOP)
    player2ScoreQueensEntry.pack(side = BOTTOM)
    
    player3ScoreQueensLabel.pack(side = TOP)
    player3ScoreQueensEntry.pack(side = BOTTOM)
    
    player4ScoreQueensLabel.pack(side = TOP)
    player4ScoreQueensEntry.pack(side = BOTTOM)

    player1ScoreQueensFrame.pack(side = LEFT)
    player2ScoreQueensFrame.pack(side = LEFT)
    player3ScoreQueensFrame.pack(side = LEFT)
    player4ScoreQueensFrame.pack(side = LEFT)

    submitQueensScoresButton.pack(side = RIGHT)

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
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckKingButtons(1))
    player1ScoreKingCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player2ScoreKingCheckbutton = Checkbutton(player2ScoreKingOfHeartsFrame, 
                                                text = "Did " + p2Name + " get the king of hearts?", 
                                                var = p2King,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckKingButtons(2))
    player2ScoreKingCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player3ScoreKingCheckbutton = Checkbutton(player3ScoreKingOfHeartsFrame, 
                                                text = "Did " + p3Name + " get the king of hearts?", 
                                                var = p3King,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckKingButtons(3))
    player3ScoreKingCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)


    player4ScoreKingCheckbutton = Checkbutton(player4ScoreKingOfHeartsFrame, 
                                                text = "Did " + p4Name + " get the king of hearts?", 
                                                var = p4King,
                                                indicatoron=False,
                                                image = unchecked,
                                                selectimage = checked,
                                                compound = "bottom",
                                                command = uncheckKingButtons(4))
    player4ScoreKingCheckbutton.config(font = ('Arial', 15), bg = 'lightgrey', fg = 'black', bd = 5)

    submitKingOfHeartsScoresButton = Button(scoringKingOfHeartsFrame, 
                                      text = "Submit scores", 
                                      font = ('Arial', 15), 
                                      bg = 'lightgrey', 
                                      fg = 'black', 
                                      bd = 5, 
                                      command = lambda: checkKingOfHeartsScore())

    ### Packing the king of Hearts frame ###

    player1ScoreKingCheckbutton.pack(side = TOP)
    
    player2ScoreKingCheckbutton.pack(side = TOP)
    
    player3ScoreKingCheckbutton.pack(side = TOP)
    
    player4ScoreKingCheckbutton.pack(side = TOP)

    player1ScoreKingOfHeartsFrame.pack(side = LEFT)
    player2ScoreKingOfHeartsFrame.pack(side = LEFT)
    player3ScoreKingOfHeartsFrame.pack(side = LEFT)
    player4ScoreKingOfHeartsFrame.pack(side = LEFT)

    submitKingOfHeartsScoresButton.pack(side = RIGHT)

    ### End of game widgets ###

    winnerIndex = findWinnerIndex()
    winner = players[winnerIndex]
    winnerScore = playerObjects[winnerIndex].score

    congratulationsLabel = Label(endBarbuGameFrame, 
                                 text = "Congratulations " + winner + ", you won this game of Barbu with a score of " + str(winnerScore) + "!",
                                 font = ("Arial", 30, "bold"),
                                 fg = "red")
    congraturlatoryImageLabel = Label(endBarbuGameFrame, image = congratulatoryImage)
    
    returnToGamesMenuButton = Button(endBarbuGameFrame, text = "Return to games menu", command = lambda: returnToGameMenu())

    ### Packing ###

    congratulationsLabel.pack(side = TOP)
    congraturlatoryImageLabel.pack(side = BOTTOM)
    returnToGamesMenuButton.pack(side = BOTTOM)

    
    remainingChoicesLabel.pack(side = LEFT)
    confirmRoundChoiceButton.pack(side = RIGHT)
    upperChoicesFrame.pack(side = TOP)

    tButton.pack(side = LEFT)
    hButton.pack(side = LEFT)
    twoButton.pack(side = LEFT)
    mButton.pack(side = LEFT)
    qButton.pack(side = LEFT)
    kButton.pack(side = LEFT)

    p1DoubleCheckbutton.pack(side = LEFT)
    p2DoubleCheckbutton.pack(side = LEFT)
    p3DoubleCheckbutton.pack(side = LEFT)
    p4DoubleCheckbutton.pack(side = LEFT)

    submitDoublesButton.pack(side = RIGHT)

    startBarbuRoundButton.pack(side = BOTTOM)

    scoreboardFrame.pack(side = TOP) # Level 2

    barbuGameFrame.pack() # Level 1

    barbuSplashScreen()

def poker():
    print("Have not yet written the code for poker (:")

chooseGame()

window.mainloop()