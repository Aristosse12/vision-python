

https://github.com/user-attachments/assets/e18f68ad-810f-4e00-aa70-cc4a14ccd62a

# Vision par ordinateur avec Python

| Script | Rôle |
|---|---|
| `suivi_objet_rouge.py` | suivi d'un objet rouge (HSV), avec ou sans enregistrement |
| `template_matching_.py` | recherche d'une cible (image, zone sélectionnée, vidéo) |
| `reconnaissance_orb.py` | reconnaissance d'un objet par points clés ORB |
| `detection_visages_photo.py`, `alarme_intrusion_visages.py` | détection de visages (Haar Cascade) |
| `verification_deux_visages.py`, `identification_photo_groupe.py` | comparaison de visages (DeepFace, SFace) |
| `alarme_visages_led_stm32.py`, `commande_led_port_serie.py` | commande d'une LED sur STM32 par port série|

![Reconnaissance ORB](images/reconnaissance-orb.jpg)

## Suivi d'un objet rouge

Programme Python qui suit un objet rouge avec une webcam et affiche l'ordre qu'un futur mini robot devra exécuter : tourner à gauche, tourner à droite, aller tout droit ou chercher la cible.

![Suivi ROUGE](images/suivi-rouge.jpg)

### Vidéo de démonstration

https://github.com/user-attachments/assets/2797d278-fb79-4990-b75b-05caf93bc510

Prochaine étape : transmettre ces ordres à un microcontrôleur, qui pilotera les moteurs en PWM.


## Lancer un script

```
pip install -r requirements.txt
python suivi_objet_rouge.py
```

Les images ne sont pas fournies : placez les vôtres avec le nom attendu par le script.
