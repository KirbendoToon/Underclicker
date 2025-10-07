import cv2
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import pygame
import time
import subprocess

p1 = subprocess.Popen(["python", "underclicker.py"])


def center_credit(credit, width, height):
    # Obtenir la taille de l'écran
    screen_width = credit.winfo_screenwidth()
    screen_height = credit.winfo_screenheight()

    # Calculer les coordonnées x et y pour centrer la fenêtre
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    # Définir la taille et la position de la fenêtre
    credit.geometry(f'{width}x{height}+{x}+{y}')
    credit.resizable(width = False, height = False)





# Fonction pour jouer la vidéo
def play_video():
    p1.terminate()
    # Ouvrir la vidéo
    video = cv2.VideoCapture('media\\credit.mp4')

    if not video.isOpened():
        result = messagebox.showerror("Erreur", "Impossible d'ouvrir la vidéo.")
        if result:
            credit.destroy()
        return

    while is_playing[0]:
        ret, frame = video.read()  # Lire une image de la vidéo
        if not ret:  
            break

        
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Convertir l'image en format PIL
        img = Image.fromarray(frame)
        img = img.resize((640, 480))  # Redimensionner à 640x480
        img_tk = ImageTk.PhotoImage(image=img)  # Convertir en PhotoImage pour Tkinter

        label.imgtk = img_tk  # Garder une référence à l'image
        label.configure(image=img_tk)  # Mettre à jour le label
        credit.update_idletasks()  # Mettre à jour l'interface
        credit.update()  # Mettre à jour la fenêtre

    video.release()

credit = Tk()
credit.iconbitmap("image/icon.ico")
credit.title("UNDERCLICKER V1.0.1 : Crédit")
credit['bg'] = 'black'


credit_width = 640
credit_height = 480
center_credit(credit, credit_width, credit_height)


pygame.mixer.init()
pygame.mixer.music.load("media/credit.mp3")
pygame.mixer.music.play(0)


label = Label(credit)
label.pack()

is_playing = [True]

# Lancer la lecture de la vidéo
play_video()


credit.destroy()

credit.mainloop()