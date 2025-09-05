from tkinter import *
from threading import Timer

#création de la fenetre principale
window=Tk()
window.configure(width=1000, height=1000)
window.title("Street Lights")

textOfLight=Label(window, text="Timer")
textOfLight.place(x=0, y=0)

#création de la list box pour choisir le temps d'attent des feux
listBox=Listbox(window)

listBox.insert(0, 5) #insérer la valeur 5 seconds à la ligne 0
listBox.insert(1, 10) #insérer la valeur 10 seconds à la ligne 1
listBox.insert(2, 15) #insérer la valeur 15 seconds à la ligne 2

listBox.grid(row=20, column=20) #placer la ListBox dans une case de la grille, à la ligne 20 et colonne 20.
listBox.select_set(0) #Sélectionne automatiquement la première valeur de la liste

# creation des button pour les feux multicouleurs
#vert
imgGreen = PhotoImage(file="green.png") #charge l’image "green.png"
greenLight = Button(window, text="green",image=imgGreen, state="disabled") #Crée un bouton dans la fenêtre window
greenLight.config(width=200, height=200)
greenLight.place(x=400, y=50)

#jaune
imgYellow = PhotoImage(file="yellow.png")
yellowLight = Button(window, text="yellow",image=imgYellow, state="disabled")
yellowLight.config(width=200, height=200)
yellowLight.place(x=400, y=250)

#vert
imgRed = PhotoImage(file="red.png")
redLight = Button(window, text="red",image=imgRed, state="disabled")
redLight.config(width=200, height=200)
redLight.place(x=400,  y=450)

#Cycle des feux
tmp = 0 #variable pour indiquer quelle feu est actif et qui alterne entre les valeurs 0 → 1 → 2 → 0
b = 0

# La classe RepeatTimer permet de répéter une fonction en boucle indéfiniment (infini) tant que tu n'arrêtes pas manuellement le timer.
class RepeatTimer(Timer):
    def run(self):
        while not self.finished.wait(self.interval):
            self.function(*self.args, **self.kwargs)

#fonction du cycle des feux
def horloge():
    global tmp
    if(tmp == 0): #feu vert actif
        greenLight.configure(state="normal")
        yellowLight.configure(state="disabled")
        redLight.configure(state="disabled")

        tmp = tmp + 1
    elif(tmp == 1): #feu jaune actif
        greenLight.configure(state="disabled")
        yellowLight.configure(state="normal")
        redLight.configure(state="disabled")
        tmp = tmp + 1
    elif(tmp == 2): #feu rouge actif
        greenLight.configure(state="disabled")
        yellowLight.configure(state="disabled")
        redLight.configure(state="normal")
        tmp = 0


timer = RepeatTimer(2,horloge) #Création d’un variable timer qui appelle la fonction horloge() toutes les 2 secondes.s

#boutton pour test pour activer les feux
def tester():
    global b #b est une variable qui indique si un timer est déjà en cours.
    global timer

    if( b == 1): #Si oui (b == 1), alors on arrête le timer actuel avec .cancel() pour ne pas avoir plusieurs cycles qui se chevauchent.
        timer.cancel()
    
    listBoxValue = listBox.selection_get() #lit la valeur sélectionnée dans la ListBox (par exemple : 5, 10, 15).

    timer = RepeatTimer(int(listBoxValue),horloge)
    timer.start()
    b =1
testButton = Button(window, text="test", state="normal", command=tester)
testButton.config(width=10)
testButton.place(x=700,  y=50)

#boutton pour quitter la fenetre
def quitter():
    window.destroy # function de quitter pour ferme la fenêtre
    
quitButton = Button(window, text="quitter", state="normal", command=quitter)
quitButton.config(width=10)
quitButton.place(x=700,  y=100)



window.mainloop()#to keep the window running or else its gonna dissapear
g
