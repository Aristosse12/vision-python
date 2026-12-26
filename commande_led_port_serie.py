import serial
import time

# Ouvrir le port serie 
port = serial.Serial(port = "COM3", baudrate = 115200, timeout = 1)

while True :
    mot = input("Taper 1 (allumer), 0 (éteindre ) ou q (quitter) : ") # commande de l'utilisateur

    if mot == 'q' :
        break

    elif mot == '1' :
        ordre = "1\n" # ordre a envoyé au STM32
        port.write(ordre.encode('utf-8')) # Protocole d'envoi 

        time.sleep(0.1) # temps d'attentes pour etre sur

        if port.in_waiting > 0 : # si le STM32 a renvoyer une reponse
            ligne_recue = port.readline().decode('utf-8').strip() # message recu en retour du STM32
            print("Message recu du Microcontroleur :", ligne_recue)

    elif mot == '0':
        ordre = "0\n"
        port.write(ordre.encode('utf-8'))

        time.sleep(0.1)

        if port.in_waiting > 0 :
            ligne_recue = port.readline().decode('utf-8').strip()
            print("Message recu du Microcontroleur :", ligne_recue)

port.close() # fermer le port
