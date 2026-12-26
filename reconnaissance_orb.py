import cv2 
import numpy as np

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

orb = cv2.ORB_create(nfeatures = 1000) # initialiser ORB ( 1000 points clés)
    
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck = True) # comparateur 

modele = cv2.imread("orb.png", 0) # charger l'image cible, 0 pou mettre en gris

kp_mod, des_mod = orb.detectAndCompute(modele, None) # recuperer coord (kp (x,y) du model et les empreintes des_mod)

img = modele # valeur initiale, évite un plantage si aucun point détecté

while True :
    ret, frame = camera.read()
    if not ret :
        break 

    hauteur, largeur, _ = frame.shape

    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    kp_cam, des_cam = orb.detectAndCompute(gris, None) # recuperer coords et emprs de camera

    if des_cam is not None : # securité pour entré seulement si on a d'empreinte (camera voit au moins qqs points)
        matchs = bf.match(des_mod, des_cam) # comparaison 

        matchs = sorted(matchs, key = lambda x : x.distance) # trie les correspondances plus fiables ( plus proches à plus loins)

    # Verifier les empreintes qui sont reconnus
        bons_matchs = 0
        for m in matchs :
            if m.distance < 45 : # on verifie combien sont a cette distance 
                bons_matchs += 1

        cv2.putText(frame, f" Matchs : {bons_matchs}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

                
        if bons_matchs > 20 : # on verifie si on a au moins 21 points
            cv2.putText(frame, "OBJET RECONNU !", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)

        # dessiner les correspondance 
        img = cv2.drawMatches(modele, kp_mod, frame, kp_cam, matchs[:20], None, flags = 2)

    cv2.imshow("Camera", frame)
    cv2.imshow("Resultat", img)
        
    if cv2.waitKey(1) & 0xFF == ord('q') :
        break

        
camera.release()
cv2.destroyAllWindows()
