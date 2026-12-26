import cv2
import numpy as np

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

ret, frame = camera.read()
if not ret :
    exit()

h_cam, l_cam, _ = frame.shape

modele = None  # Aucune cible verouillée au démarrage

codec = cv2.VideoWriter_fourcc(* 'XVID')
enregistreur = cv2.VideoWriter("detection_roi.avi", codec, 20.0, (l_cam, h_cam))

while True :
    ret, frame = camera.read()
    if not ret :
        break

    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Lancer le dessin et calcul si une cible a été sélectionnée

    if modele is not None :

        scores = cv2.matchTemplate(gris, modele, cv2.TM_CCOEFF_NORMED)
        _, score_max, _, pos_max = cv2.minMaxLoc(scores)

        cv2.putText(frame, f"Score = {int(score_max * 100)}%", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,0,255), 2)

        if score_max > 0.75 :
        
            coin_haut_gauche = pos_max
            coin_bas_droite = (pos_max[0] + largeur, pos_max[1] + hauteur)
        
            cv2.rectangle(frame, coin_haut_gauche, coin_bas_droite, (0,255,0), 2)
        
            cv2.putText(frame, f"REC", (l_cam - 100, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,0,255), 2)
            enregistreur.write(frame)

    else :
        cv2.putText(frame, "Appuyez sur 's' pour entourer une cible", (20,40), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,255), 2)


    cv2.imshow("Camera", frame)
    cv2.imshow("Masque gris", gris)

    touche = cv2.waitKey(1) & 0xFF

    if touche == ord('q') :
        break

    elif touche == ord('s') : # Si  on appui sur s on selectionne la cible

        zone = cv2.selectROI("Selectionner la cible", frame, showCrosshair = True)
        cv2.destroyWindow("Selectionner la cible") # Ferme uniquement la fenêtre de sélection 

        x, y, largeur, hauteur = zone

        if largeur > 0 and hauteur > 0 : # Verifiez qu'on a tracé un rectangle
            modele = cv2.cvtColor(frame[y : y + hauteur, x : x + largeur], cv2.COLOR_BGR2GRAY) # decoupe notre model en niveau de gris 


enregistreur.release()
camera.release()
cv2.destroyAllWindows()
