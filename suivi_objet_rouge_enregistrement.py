import cv2 
import numpy as np

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW) # ouvrir la camera plus rapidement

ret, frame = camera.read()
if not ret :
    exit()

hauteur, largeur, _ = frame.shape

codec = cv2.VideoWriter_fourcc(* 'XVID') # le codec
enregistreur = cv2.VideoWriter("alerte_intrusion.avi",codec, 20.0, (largeur,hauteur)) # initialiser l'enregistreur

while True :
    ret, frame = camera.read()
    if not ret :
        break

    hauteur, largeur, _ = frame.shape # recuperer les donnees de la cam
    centre_x = largeur // 2 # calculer le centre de l'image 

    # Afficher les lignes verticales : couloir de visé
    cv2.line(frame,(centre_x - 60, 0), (centre_x - 60, hauteur), (255,255,255), 2)
    cv2.line(frame,(centre_x + 60, 0), (centre_x + 60, hauteur), (255,255,255), 2)
    
    hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    masque1 = cv2.inRange(hsv, np.array([0, 180, 100]), np.array([10, 255, 255]))
    masque2 = cv2.inRange(hsv, np.array([170, 180, 100]), np.array([179, 255, 255]))

    masque = cv2.bitwise_or(masque1, masque2)

    # Frontière et contours autpours du blanc
    contours,_ = cv2.findContours(masque, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    
    if len(contours) > 0 : #Verifiez qu'on a au moins un objet
        plus_gros = max(contours, key = cv2.contourArea) # Filtrer et garder que l'objet avec le plus gros pixel 
        surface = cv2.contourArea(plus_gros) 

        if surface > 1000 : # Securité pour que le viseur ne saute pas partout
            M = cv2.moments(plus_gros) # trouver le centre de gravité

            if M["m00"] != 0 : # pour eviter de faire une / par 0

                cx = int(M["m10"] / M["m00"]) # Moyenne des pixels horizontals (le milieu)
                cy = int(M["m01"] / M["m00"]) # Hauteur moyennes de l'objets 

                # Dessiner le viseur 
                cv2.circle(frame, (cx,cy), 10, (0,255,0), -1) # centre(x,y) , rayon 10px, couleur BGR(verte), epaisseur (-1 cercle plein)

                # Ecrire du text sur les pixels de l'image
                cv2.putText(frame, f"X:{cx} Y:{cy}", (cx+15,cy), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

                if cx < (centre_x - 60) : # cible en zone gauche
                    message = "TOURNER A GAUCHE"
                    couleur = (0,255,255)
                
                elif cx > (centre_x + 60) : # cible en zone droite 
                    message = "TOURNER A DROITE"
                    couleur = (0,255,255)
                
                else :  # cible en face
                    message = "CIBLE VERROUILLE : TOUT DROIT"
                    couleur = (0,255,0)

                cv2.putText(frame, f"{message}", (20,40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,couleur, 2)

                cv2.putText(frame, f"REC", (largeur - 100, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,(0,0,255), 2) # Texte pour REC 
                enregistreur.write(frame) # lancer l'enregistrement 

    else : 
        message = "RECHERCHE CIBLE..."
        couleur = (0,0,255)

        cv2.putText(frame, message, (20,40), cv2.FONT_HERSHEY_SIMPLEX, 0.7,couleur, 2)
    
    cv2.imshow("Camera", frame)
    cv2.imshow("Masque Rouge", masque)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
       break

enregistreur.release()  
camera.release()
cv2.destroyAllWindows()
