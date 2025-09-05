#-----------------window creation---------------------------------------------------------------------------#


# * means Import all classes and functions from the tkinter library
#tkinter library is used foe GUI like windows buttons etc

from tkinter import *

# Create the main application window
fenetre = Tk()  # This creates an empty window

#-----------------window parametres---------------------------------------------------------------------------#

fenetre.title("My first window")
fenetre.configure(bg="beige")
fenetre.configure(width=200, height=100)

#-----------------window Text---------------------------------------------------------------------------#
def DitBonjour():
 text1=Label(fenetre, text="bonjour") # creating a text by placing label inside the `fenetre` window with the text "bonjour", the text is assigned to a variable text1
 text1.place(x=0,y=0) # x=0, y=0 puts the text at the top-left corner of the window.
 text1.config(fg='black', font=('times', 20, 'bold')) # - fg='black': sets the text color to black (foreground color).
# - font=('times', 20, 'bold'): sets the font style to Times New Roman, size 20, and makes it bold.

#-----------------Button---------------------------------------------------------------------------#

Bouton1=Button(fenetre, text=('Cliquer'), command=DitBonjour) # Create a Button and assign it to the variable `Bouton1`
Bouton1.place(x=50,y=50) # Position the button in the window
Bouton1.configure(text='ok')

#-----------------window closing---------------------------------------------------------------------------#


# Start the event loop that waits for user interaction
fenetre.mainloop()  # Keeps the window open and responsive until manually closed


