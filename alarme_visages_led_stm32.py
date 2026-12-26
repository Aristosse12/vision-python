import cv2
import numpy as np 
import pandas as pd
import serial
import time

port = serial.Serial(port = "COM3", baudrate = 115200, timeout = 1)

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
ret, frame = camera.read()
if not ret :
    exit()

hauteur, largeur, _ = frame.shape

# Configurer le detecteur de visage integrer Open CV
detecteur = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

etat_led = "0"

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

        cv2.putText(frame,f"INTRUS DETECTE - LED ON",(20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,0,255), 2)

        if etat_led != "1" :
            port.write(b"1\n")
            etat_led = "1"

    else :
        cv2.putText(frame,f"RAS - LED OFF",(20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,255,0), 2) 

        if etat_led != "0" :
            port.write(b"0\n")
            etat_led = "0"

    cv2.imshow("Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q') :
        break

port.close()
camera.release()
cv2.destroyAllWindows()
