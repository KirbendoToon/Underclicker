from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import pygame

inst = Tk()

inst3 = None
inst4 = None
inst5 = None
inst6 = None
inst7 = None
inst8 = None
inst9 = None
flowey = None
patiencelabel = None
bravelabel = None
perselabel = None
integrelabel = None
justicelabel = None
gentillabel = None

def fermer_fenetre(event):
    print("Espace pressé, fermeture de la fenêtre.")
    inst.destroy()

def center_story(inst, width, height):
    # Obtenir la taille de l'écran
    screen_width = inst.winfo_screenwidth()
    screen_height = inst.winfo_screenheight()

    # Calculer les coordonnées x et y pour centrer la fenêtre
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    # Définir la taille et la position de la fenêtre
    inst.geometry(f'{width}x{height}+{x}+{y}')
    inst.resizable(width = False, height = False)
    inst['bg'] ='black'

pygame.mixer.init()
pygame.mixer.music.load("media\\start.mp3")
pygame.mixer.music.play(-1)

story_width = 640
story_height = 480
center_story(inst, story_width, story_height)


inst.title('UNDERCLICKER V1.0.1 : Instruction')
inst.iconbitmap("image\\icon.ico")

titreimage = Image.open("image\\inst\\welcome.png").resize((480,110))
titreimage = ImageTk.PhotoImage(titreimage)

floweyimage = Image.open("image\\inst\\barrier.png").resize((320,240))
floweyimage = ImageTk.PhotoImage(floweyimage)

patienceimage = Image.open("image\\inst\\patience.png").resize((32,32))
patienceimage = ImageTk.PhotoImage(patienceimage)

braveimage = Image.open("image\\inst\\Bravoure.png").resize((32,32))
braveimage = ImageTk.PhotoImage(braveimage)

integreimage = Image.open("image\\inst\\Intégrité.png").resize((32,32))
integreimage = ImageTk.PhotoImage(integreimage)

perseimage = Image.open("image\\inst\\Persévérance.png").resize((32,32))
perseimage = ImageTk.PhotoImage(perseimage)

gentilimage = Image.open("image\\inst\\Gentilesse.png").resize((32,32))
gentilimage = ImageTk.PhotoImage(gentilimage)

justiceimage = Image.open("image\\inst\\Justice.png").resize((32,32))
justiceimage = ImageTk.PhotoImage(justiceimage)

titremenuimage = Label(inst, image=titreimage, bd=0)
titremenuimage.pack(pady=20)
titremenuimage.place(x=80, y=0)

inst1 = Label(inst, text="Bienvenue dans Underclicker ! \n Le 1er clicker dans le thème de Undertale, \n pour VOUS aider dans Undertale", fg="white", bg="black")
inst1['font']=('Determination Mono Web', 20)
inst1.place(x=25, y=100)

inst2 = Label(inst, text="Le but de Underclciker, est de débloquer \n tous les objets de l'UNDERGROUND \n et de détruire la barrière", fg="white", bg="black")
inst2['font']=('Determination Mono Web', 20)
inst2.place(x=30, y=200)

suivant = Label(inst, text="[PRESS SPACE TO CONTINUE]", fg='gray', bg='black')
suivant['font']=('Determination Mono Web', 20)
suivant.place(x=160, y=430)

info = Label(inst, text="UNDERCLICKER V1.0.1  MATHEO ROBIN FAYET 2024 - 2025", fg='gray', bg='black')
info['font']=('Determination Mono Web', 12)
info.place(x=0, y=460)

def inst_label1(event):
    global inst3, flowey  # Utiliser la variable globale pour accéder au label
    inst1.destroy() 
    inst2.destroy() 
    inst3 = Label(inst, text="Pour atteindre la barrière \n il faudra acheter les 6 âmes des \n 6 enfants ayant déjà chuté, il y a...", fg="white", bg="black")
    inst3['font']=('Determination Mono Web', 20)
    inst3.place(x=80, y=100)

    flowey = Label(inst, image=floweyimage, bd=0)
    flowey.pack(pady=20)
    flowey.place(x=180, y=190)

    inst.bind("<space>", inst_label2)
    return inst3, flowey


def inst_label2(event):
    global inst3, flowey, inst4, inst5, inst6, inst7, inst8, inst9, patiencelabel, bravelabel, justicelabel, integrelabel, perselabel, gentillabel
    if inst3 is not None:
        inst3.destroy()
        inst3 = None
    if flowey is not None:
        flowey.destroy()
        flowey = None

    inst4 = Label(inst, text="L'Âme de Patience", fg='white', bg='black')
    inst4['font']=('Determination Mono Web', 20)
    inst4.place(x=80, y=100)

    patiencelabel = Label(inst, image=patienceimage, bd=0)
    patiencelabel.pack(pady=20)
    patiencelabel.place(x=350, y=100)

    inst5 = Label(inst, text="L'Âme de Bravoure", fg='white', bg='black')
    inst5['font']=('Determination Mono Web', 20)
    inst5.place(x=80, y=150)

    bravelabel = Label(inst, image=braveimage, bd=0)
    bravelabel.pack(pady=20)
    bravelabel.place(x=350, y=150)

    inst6 = Label(inst, text="L'Âme d'Intégrité", fg='white', bg='black')
    inst6['font']=('Determination Mono Web', 20)
    inst6.place(x=80, y=200)

    integrelabel = Label(inst, image=integreimage, bd=0)
    integrelabel.pack(pady=20)
    integrelabel.place(x=350, y=200)

    inst7 = Label(inst, text="L'Âme de Perseverance", fg='white', bg='black')
    inst7['font']=('Determination Mono Web', 20)
    inst7.place(x=80, y=250)

    perselabel = Label(inst, image=perseimage, bd=0)
    perselabel.pack(pady=20)
    perselabel.place(x=380, y=250)

    inst8 = Label(inst, text="L'Âme de Gentilesse", fg='white', bg='black')
    inst8['font']=('Determination Mono Web', 20)
    inst8.place(x=80, y=300)

    gentillabel = Label(inst, image=gentilimage, bd=0)
    gentillabel.pack(pady=20)
    gentillabel.place(x=350, y=300)

    inst9 = Label(inst, text="L'Âme de Justice", fg='white', bg='black')
    inst9['font']=('Determination Mono Web', 20)
    inst9.place(x=80, y=350)

    justicelabel = Label(inst, image=justiceimage, bd=0)
    justicelabel.pack(pady=20)
    justicelabel.place(x=350, y=350)

    inst.bind("<space>", inst_label3)
    return inst4, inst5, inst6, inst7, inst8, inst9, patiencelabel, bravelabel, justicelabel, integrelabel, perselabel, gentillabel

def inst_label3(event):
    global inst4, inst5, inst6, inst7, inst8, inst9
    global patiencelabel, bravelabel, justicelabel, integrelabel, perselabel, gentillabel
    if inst4 is not None:
        inst4.destroy()
        inst4 = None
    if inst5 is not None:
        inst5.destroy()
        inst5 = None
    if inst6 is not None:
        inst6.destroy()
        inst6 = None
    if inst7 is not None:
        inst7.destroy()
        inst7 = None
    if inst8 is not None:
        inst8.destroy()
        inst8 = None
    if inst9 is not None:
        inst9.destroy()
        inst9 = None

    if patiencelabel is not None:
        patiencelabel.destroy()
        patiencelabel = None
    if bravelabel is not None:
        bravelabel.destroy()
        bravelabel = None
    if integrelabel is not None:
        integrelabel.destroy()
        integrelabel = None
    if perselabel is not None:
        perselabel.destroy()
        perselabel = None
    if gentillabel is not None:
        gentillabel.destroy()
        gentillabel = None
    if justicelabel is not None:
        justicelabel.destroy()
        justicelabel = None

    
    inst10 = Label(inst, text="Avec ces 6 Âmes, vous allez pouvoir\n accéder à la barrière\n et vous enfuir de l'Underground", fg='white', bg='black')
    inst10['font']=('Determination Mono Web', 20)
    inst10.place(x=60, y=100)

    inst11 = Label(inst, text="Bonne Chance ;)", fg='white', bg='black')
    inst11['font']=('Determination Mono Web', 20)
    inst11.place(x=80, y=200)

    inst.bind("<space>", fermer_fenetre)





inst.bind("<space>", inst_label1)

inst.mainloop()