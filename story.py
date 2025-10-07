import cv2
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import pygame
import time




def center_story(story, width, height):
    # Obtenir la taille de l'écran
    screen_width = story.winfo_screenwidth()
    screen_height = story.winfo_screenheight()

    # Calculer les coordonnées x et y pour centrer la fenêtre
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    # Définir la taille et la position de la fenêtre
    story.geometry(f'{width}x{height}+{x}+{y}')
    story.resizable(width = False, height = False)





# Fonction pour jouer la vidéo
def play_video():
    # Ouvrir la vidéo
    video = cv2.VideoCapture('media\\story.mp4')

    if not video.isOpened():
        result = messagebox.showerror("Erreur", "Impossible d'ouvrir la vidéo.")
        if result:
            story.destroy()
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
        story.update_idletasks()  # Mettre à jour l'interface
        story.update()  # Mettre à jour la fenêtre

        skip = Label(story, text="[PRESS Z TO SKIP]", fg='gray', bg='black')
        skip['font']=('Determination Mono Web', 16)
        skip.place(x=0, y=455)

    video.release()

def fermer_video(event):
    print("Z pressé, fermeture de la vidéo.")
    is_playing[0] = False
    label.configure(image='')
    pygame.mixer.music.unload
    pygame.mixer.music.load("media/title.mp3")
    pygame.mixer.music.play(0)

story = Tk()
story.iconbitmap("image/icon.ico")
story.title("UNDERCLICKER V1.0.1 : Story")
story['bg'] = 'black'


story_width = 640
story_height = 480
center_story(story, story_width, story_height)


pygame.mixer.init()
pygame.mixer.music.load("media/story4.mp3")
pygame.mixer.music.play(0)


label = Label(story)
label.pack()

is_playing = [True]

story.bind("<z>", fermer_video)

# Lancer la lecture de la vidéo
play_video()


def fermer_fenetre(event):
    print("Espace pressé, fermeture de la fenêtre.")
    story.destroy()


titreimage = Image.open("image\\wtitlefond.png").resize((480,110))
titreimage = ImageTk.PhotoImage(titreimage)



start = Label(story, text="[PRESS SPACE TO CONTINUE]", fg='gray', bg='black')
start['font']=('Determination Mono Web', 20)
start.place(x=160, y=320)

info = Label(story, text="UNDERCLICKER V1.0.1 MATHEO ROBIN FAYET 2024 - 2025", fg='gray', bg='black')
info['font']=('Determination Mono Web', 12)
info.place(x=0, y=460)

titremenuimage = Label(story, image=titreimage, bd=0)
titremenuimage.pack(pady=20)
titremenuimage.place(x=80, y=0)

story.bind("<space>", fermer_fenetre)



story.mainloop()