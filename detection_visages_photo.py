import cv2
import numpy as np

photo = cv2.imread("photo.jpg")
photo = cv2.resize(photo, (600, 450))

gris = cv2.cvtColor(photo, cv2.COLOR_BGR2GRAY)

detecteur = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

visages = detecteur.detectMultiScale(gris, scaleFactor = 1.1, minNeighbors = 6)

if len(visages) > 0 :
    for (x, y, l, h) in visages :
        cv2.rectangle(photo, (x,y), (x + l, y + h), (0,0,255), 2) 

    cv2.putText(photo,f"Visages : {len(visages)}",(20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,0,255), 2)

cv2.imshow("Photo", photo)
cv2.waitKey(0)
cv2.destroyAllWindows()

print("Je detecte :",len(visages),"visages")
