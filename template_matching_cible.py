import cv2
import numpy as np

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

ret, frame = camera.read()
if not ret :
    exit()

hauteur, largeur, _ = frame.shape

#Charger l'image cible en format Gris et recuperer les coords 2D
modele = cv2.imread("cible.png", 0)
modele = cv2.resize(modele, (100,62)) # redimensionner 
h_mod, l_mod = modele.shape 

codec = cv2.VideoWriter_fourcc(* 'XVID')
enregistreur = cv2.VideoWriter("detection_objet.avi", codec, 20.0, (largeur, hauteur))

while True :
    ret, frame = camera.read()
    if not ret :
        break

    hauteur, largeur, _ = frame.shape
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    #configurer Match Template
    scores = cv2.matchTemplate(gris, modele, cv2.TM_CCOEFF_NORMED)
    _, score_max, _, pos_max = cv2.minMaxLoc(scores) # recuperer score max et la position coin haut gauche

    cv2.putText(frame, f"Score = {int(score_max * 100)}%", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,0,255), 2)

    if score_max > 0.75 :

        coin_haut_gauche = pos_max
        coin_bas_droite = (pos_max[0] + l_mod, pos_max[1] + h_mod)

        cv2.rectangle(frame, coin_haut_gauche, coin_bas_droite, (0,255,0), 2)

        cv2.putText(frame, f"REC", (largeur - 100, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,0,255), 2)
        enregistreur.write(frame)

    cv2.imshow("Camera", frame)
    cv2.imshow("Masque gris", gris)

    if cv2.waitKey(1) & 0xFF == ord('q') :
        break

    
enregistreur.release()
camera.release()
cv2.destroyAllWindows()
