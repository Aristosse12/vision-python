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

![Suivi ROUGE](images/suivi-rouge.jpg)

## Lancer un script

```
pip install -r requirements.txt
python suivi_objet_rouge.py
```

Les images ne sont pas fournies : placez les vôtres avec le nom attendu par le script.
