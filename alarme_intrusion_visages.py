import cv2
import numpy as np 
import pandas as pd

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
ret, frame = camera.read()
if not ret :
    exit()

hauteur, largeur, _ = frame.shape

# Configurer le detecteur de visage integrer Open CV
detecteur = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

codec = cv2.VideoWriter_fourcc(* 'XVID')
enregistreur = cv2.VideoWriter("alarme_intrusion.avi", codec, 20.0, (largeur, hauteur))

historique_detection = [] #liste pour le nombr de visages vu à chaque alerte

while True :
    ret, frame = camera.read()
    if not ret : 
        break 

    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # lancer le detecteur de visage sur l'image en gris 
    visages = detecteur.detectMultiScale(gris, scaleFactor = 1.1, minNeighbors = 8)

    if len(visages) > 0 : #verifiez qu'au moins un visage detecter
        for (x, y, l, h) in visages : # parcourir tous les visages trouvés
            cv2.rectangle(frame, (x,y), (x + l, y + h), (0,0,255), 2) # tracer un rectangle sur les visages

        cv2.putText(frame,f"Visages : {len(visages)}",(20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,0,255), 2)
        enregistreur.write(frame)

        historique_detection.append(len(visages)) #on ajoute le nombre de visages à l'historique

    else :
      cv2.putText(frame,f"ZONE SECURISEE",(20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,255,0), 2) 


    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q') :
        break

enregistreur.release()
camera.release()
cv2.destroyAllWindows()

if len(historique_detection) > 0 : 
    tableau = np.array(historique_detection) #convertir la liste Python en Numpy
    np.savetxt("historique.txt", tableau, fmt = "%d") # enregistrer le tableau txt 

    print(len(tableau))
    print(tableau.max())
