import time
start=time.time()
def Timer(seconds): #fonction du chrono
 print("Début chrono : ", seconds)
 for i in range (0,seconds+1): #pour qu'il commence du 0 à seconds
     print(i)
     time.sleep(1) #Attendre une seconde pour chaque itération
 print("Fin Timer")
t=int(input("Entré le temps du chrono: ")) #entrer une valeur comme int 
Timer(t)#Appel au fonction du chrono
