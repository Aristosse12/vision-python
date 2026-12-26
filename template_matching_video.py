import cv2
import numpy as np

video = cv2.VideoCapture("alarme_intrusion.avi")
ret, frame = video.read()
if not ret :
    exit()

zone = cv2.selectROI("Selectionner la cible", frame, showCrosshair = True)
cv2.destroyWindow("Selectionner la cible") 

x, y, largeur, hauteur = zone

if largeur > 0 and hauteur > 0 : 
    modele = cv2.cvtColor(frame[y : y + hauteur, x : x + largeur], cv2.COLOR_BGR2GRAY)

while True :
    ret, frame = video.read()
    if not ret :
        break

    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    scores = cv2.matchTemplate(gris, modele, cv2.TM_CCOEFF_NORMED)
    _, score_max, _, pos_max = cv2.minMaxLoc(scores)
    
    cv2.putText(frame, f"Score = {int(score_max * 100)}%", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,0,255), 2)

    if score_max > 0.65 :
            
        coin_haut_gauche = pos_max
        coin_bas_droite = (pos_max[0] + largeur, pos_max[1] + hauteur)
            
        cv2.rectangle(frame, coin_haut_gauche, coin_bas_droite, (0,255,0), 2)

        cv2.putText(frame, f"CIBLE RECONNUE",(20,100), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,255), 2)

    if cv2.waitKey(30) & 0xFF == ord('q') :
        break 

    cv2.imshow("MA VIDEO", frame)

video.release()
cv2.destroyAllWindows()
