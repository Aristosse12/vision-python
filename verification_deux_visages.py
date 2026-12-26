import cv2
from deepface import DeepFace

print("Chargement des images")
img1 = cv2.imread("deep.jpg")
img2 = cv2.imread("groupe.jpg")

if img1 is None or img2 is None :
    print("ERREUR : Une image est introuvable dans le dossier")


img1_reduite = cv2.resize(img1, (0, 0), fx = 0.5, fy = 0.5)
img2_reduite = cv2.resize(img2, (0, 0), fx = 0.5, fy = 0.5)

print("Lancement analyse IA (SFACE)")
resultat = DeepFace.verify(img1_path = img1_reduite, img2_path = img2_reduite, model_name = "SFace", enforce_detection = False)

print("Resultat :", resultat["verified"])
