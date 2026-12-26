import cv2
from deepface import DeepFace

photo_groupe = cv2.imread("photo.jpg")

#On decoupe les visages detectés dans la photo de groupe 
visages = DeepFace.extract_faces(img_path = photo_groupe, detector_backend ="opencv", enforce_detection = False)

print(f"Nombres de visages trouvés dans le groupe : {len(visages)}") #on affiche le nombre de visage 

# parcourir les visages trouvés et les comparés avec la cible 

for visage in visages :
    zone = visage["facial_area"]
    x, y, l, h = zone["x"], zone["y"], zone["w"] , zone["h"]

    # decouper le visage avec le silicing Numpy
    visage_decoupe = photo_groupe[y : y + h, x : x + l]

    # comparer le visage avec la photo de la cible 
    verif = DeepFace.verify(img1_path="groupe.jpg", img2_path = visage_decoupe, model_name = "SFace", enforce_detection = False)

    if verif["distance"] < 0.35 : #verifiez la distance au lieu de verified pou etre strict 

        cv2.rectangle(photo_groupe, (x,y), (x+l,y+h), (0,255,0), 3) # encadrer l'image en vert
        cv2.putText(photo_groupe, "MOI !", (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)

    else :
        cv2.rectangle(photo_groupe, (x,y), (x+l, y+h), (0,0,255), 2)

    cv2.putText(photo_groupe, f"{verif['distance'] : .2f}", (x,y), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)


cv2.imshow("Identification dans la foule", photo_groupe)
cv2.waitKey(0)
cv2.destroyAllWindows()
