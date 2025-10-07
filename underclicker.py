from tkinter import * # Bibliothèque principale pour les fenêtre
from PIL import ImageTk, Image # Bibliothèque pour les images
import pygame # Bibliothèque de jeux utilisée pour la musique
import os # Bibliothèque pour accèder à l'OS
from tkinter import messagebox # Bibliothèque Tkinter pour les boîte de message
import subprocess
import time


# Musique d'arrière plan

pygame.mixer.init() # Initialisation de pygame
pygame.mixer.music.load("media\\music1.mp3") # Chargement de la musique
pygame.mixer.music.play(-1) # Lancement de la musique en boucle

underclickerhome = Tk () # Initialisation de la fenêtre principal

# Variable de base

click = 0    # Nombre de départ du label click
timer_running_baton = False
timer_running_toy = False
timer_running_poele = False
timer_running_balle = False
timer_running_dague = False
timer_running_vrai = False

appdata_local = os.path.join(os.environ['LOCALAPPDATA'])
undertalebnp_folder = os.path.join(appdata_local, 'UNDERTALEBNP')
file_path = os.path.join(undertalebnp_folder, 'file0')

print(f"Le chemin vers le dossier AppData\\Local est : {appdata_local}")

file_path2 = os.path.join('.\\obtain.soul')



patienceimage = Image.open("image\\inst\\patience.png").resize((48,48))
patienceimage = ImageTk.PhotoImage(patienceimage)

braveimage = Image.open("image\\inst\\Bravoure.png").resize((48,48))
braveimage = ImageTk.PhotoImage(braveimage)

integreimage = Image.open("image\\inst\\Intégrité.png").resize((48,48))
integreimage = ImageTk.PhotoImage(integreimage)

perseimage = Image.open("image\\inst\\Persévérance.png").resize((48,48))
perseimage = ImageTk.PhotoImage(perseimage)

gentilimage = Image.open("image\\inst\\Gentilesse.png").resize((48,48))
gentilimage = ImageTk.PhotoImage(gentilimage)

justiceimage = Image.open("image\\inst\\Justice.png").resize((48,48))
justiceimage = ImageTk.PhotoImage(justiceimage)

tem = Image.open("image\\secret.png").resize((48,48))
tem = ImageTk.PhotoImage(tem)


def opename():
    print('SHOP ÂME OUVERT')
    
    ame = open('obtain.soul','r')
    obtain = ame.read()
    print('obtain.soul : ', obtain)
    ame.close()

    pygame.mixer.music.unload
    pygame.mixer.music.load("media\\finale.mp3")
    pygame.mixer.music.play(-1)

    underclickerame = Toplevel()
    underclickerame.title("UNDERCLICKER V1.0.1 : ÂME")
    wx = underclickerame.winfo_screenwidth() // 2 - 0
    wy = underclickerame.winfo_screenheight() // 2 - 350
    underclickerame.geometry(f'480x640+{wx}+{wy}')
    underclickerame.resizable(width = False, height = False)
    underclickerame['bg'] = 'black'
    
    
        

    # Bouton Ame

    bouttoname1 = Button(underclickerame, text="Âme de Patience \n 50K Click", fg='white', bg='black', command=ame_1)
    bouttoname1['font']=('Determination Mono Web', 18)
    bouttoname1.place(x=0, y=0, width=360, height=90)

    patiencelabel = Label(underclickerame, image=patienceimage, bd=0)
    patiencelabel.pack(pady=20)
    patiencelabel.place(x=390, y=20)

    bouttoname2 = Button(underclickerame, text="Âme de Bravoure \n 55K Click", fg='white', bg='black', command=ame_2)
    bouttoname2['font']=('Determination Mono Web', 18)
    bouttoname2.place(x=0, y=90, width=360, height=90)

    bravelabel = Label(underclickerame, image=braveimage, bd=0)
    bravelabel.pack(pady=20)
    bravelabel.place(x=390, y=110)

    bouttoname3 = Button(underclickerame, text="Âme de l'Intégrité \n 60K Click", fg='white', bg='black', command=ame_3)
    bouttoname3['font']=('Determination Mono Web', 18)
    bouttoname3.place(x=0, y=180, width=360, height=90)

    integrelabel = Label(underclickerame, image=integreimage, bd=0)
    integrelabel.pack(pady=20)
    integrelabel.place(x=390, y=200)

    bouttoname4 = Button(underclickerame, text="Âme de Perseverance \n 65K Click", fg='white', bg='black', command=ame_4)
    bouttoname4['font']=('Determination Mono Web', 18)
    bouttoname4.place(x=0, y=270, width=360, height=90)

    perselabel = Label(underclickerame, image=perseimage, bd=0)
    perselabel.pack(pady=20)
    perselabel.place(x=390, y=290)

    bouttoname5 = Button(underclickerame, text="Âme de Gentillesse \n 75K Click", fg='white', bg='black', command=ame_5)
    bouttoname5['font']=('Determination Mono Web', 18)
    bouttoname5.place(x=0, y=360, width=360, height=90)

    gentillabel = Label(underclickerame, image=gentilimage, bd=0)
    gentillabel.pack(pady=20)
    gentillabel.place(x=390, y=380)

    bouttoname6 = Button(underclickerame, text="Âme de Justice \n 100K Click", fg='white', bg='black', command=ame_6)
    bouttoname6['font']=('Determination Mono Web', 18)
    bouttoname6.place(x=0, y=450, width=360, height=90)
    

    justicelabel = Label(underclickerame, image=justiceimage, bd=0)
    justicelabel.pack(pady=20)
    justicelabel.place(x=390, y=470)

    

    # Bouton Shop

    def tuer_ame():
        pygame.mixer.music.unload
        pygame.mixer.music.load("media\\shop.mp3")
        pygame.mixer.music.play(-1)
        underclickerame.destroy()
        print("fenetre fermer")

    bouttonshop_shop = Button(underclickerame, text='SHOP', fg='white', bg='black', command=tuer_ame)
    bouttonshop_shop['font']=('Determination Mono Web', 20)
    bouttonshop_shop.place(x=0,y=545, width=480, height=100)


def ame_1():
    print('Patience')
    if float(click['text']) > 0:
        if float(click['text']) >= 50000:
            click['text'] = float(click['text']) - 50000
                        # Vérifier si le fichier existe          
            if os.path.exists(file_path2):
                # Lire le contenu du fichier et modifier la ligne 11
                with open(file_path2, 'r', encoding='utf-8') as file:
                    lines = file.readlines()

                # Vérifier si la ligne 11 existe
                if len(lines) >= 1:
                    try:
                        # Convertir le contenu de la ligne 11 en entier
                        current_value = int(lines[0].strip())  # Ligne 11 correspond à l'index 10
                        new_value = current_value + 1  # Ajouter 1

                        # Modifier la ligne 11 avec la nouvelle valeur
                        lines[0] = str(new_value)  # Convertir en chaîne et ajouter un saut de ligne

                        # Écrire le contenu modifié dans le fichier
                        with open(file_path2, 'w', encoding='utf-8') as file:
                            file.writelines(lines)

                        messagebox.showwarning("Âme", f"Âme de Patience Obtenue")
                        ame = open('obtain.soul','r')
                        obtain = ame.read()
                        print('obtain.soul : ', obtain)
                        ame.close()
                    except ValueError:
                        messagebox.showwarning("Erreur", "Erreur : La ligne 1 ne contient pas un nombre valide.")
                else:
                    messagebox.showwarning("Erreur", "Le fichier ne contient pas assez de lignes.")
            else:
                messagebox.showwarning("Erreur", f"Le fichier {file_path2} n'existe pas.")
                click['text'] = click['text'] + 50000
        else:
            messagebox.showwarning("Erreur", "Tu n'as pas assez de clic")
    else:
        messagebox.showwarning("Erreur", f"Impossible, car la valeur est inférieure ou égale à 0.")

def ame_2():
    print('Bravoure')
    if float(click['text']) > 0:
        if float(click['text']) >= 55000:
            click['text'] = float(click['text']) - 55000
                        # Vérifier si le fichier existe
            if os.path.exists(file_path2):
                # Lire le contenu du fichier et modifier la ligne 11
                with open(file_path2, 'r', encoding='utf-8') as file:
                    lines = file.readlines()

                # Vérifier si la ligne 11 existe
                if len(lines) >= 1:
                    try:
                        # Convertir le contenu de la ligne 11 en entier
                        current_value = int(lines[0].strip())  # Ligne 11 correspond à l'index 10
                        new_value = current_value + 1  # Ajouter 1

                        # Modifier la ligne 11 avec la nouvelle valeur
                        lines[0] = str(new_value)  # Convertir en chaîne et ajouter un saut de ligne

                        # Écrire le contenu modifié dans le fichier
                        with open(file_path2, 'w', encoding='utf-8') as file:
                            file.writelines(lines)

                        messagebox.showwarning("Âme", f"Âme de Bravoure Obtenue")
                        ame = open('obtain.soul','r')
                        obtain = ame.read()
                        print('obtain.soul : ', obtain)
                        ame.close()
                    except ValueError:
                        messagebox.showwarning("Erreur", "Erreur : La ligne 1 ne contient pas un nombre valide.")
                else:
                    messagebox.showwarning("Erreur", "Le fichier ne contient pas assez de lignes.")
            else:
                messagebox.showwarning("Erreur", f"Le fichier {file_path2} n'existe pas.")
                click['text'] = click['text'] + 55000
        else:
            messagebox.showwarning("Erreur", "Tu n'as pas assez de clic")
    else:
        messagebox.showwarning("Erreur", f"Impossible, car la valeur est inférieure ou égale à 0.")
           
    

def ame_3():
    print('Intégritée')
    if float(click['text']) > 0:
        if float(click['text']) >= 60000:
            click['text'] = float(click['text']) - 60000
                        # Vérifier si le fichier existe
            if os.path.exists(file_path2):
                # Lire le contenu du fichier et modifier la ligne 11
                with open(file_path2, 'r', encoding='utf-8') as file:
                    lines = file.readlines()

                # Vérifier si la ligne 11 existe
                if len(lines) >= 1:
                    try:
                        # Convertir le contenu de la ligne 11 en entier
                        current_value = int(lines[0].strip())  # Ligne 11 correspond à l'index 10
                        new_value = current_value + 1  # Ajouter 1

                        # Modifier la ligne 11 avec la nouvelle valeur
                        lines[0] = str(new_value)  # Convertir en chaîne et ajouter un saut de ligne

                        # Écrire le contenu modifié dans le fichier
                        with open(file_path2, 'w', encoding='utf-8') as file:
                            file.writelines(lines)

                        messagebox.showwarning("Âme", f"Âme d'Intégritée Obtenue")
                        ame = open('obtain.soul','r')
                        obtain = ame.read()
                        print('obtain.soul : ', obtain)
                        ame.close()
                    except ValueError:
                        messagebox.showwarning("Erreur", "Erreur : La ligne 1 ne contient pas un nombre valide.")
                else:
                    messagebox.showwarning("Erreur", "Le fichier ne contient pas assez de lignes.")
            else:
                messagebox.showwarning("Erreur", f"Le fichier {file_path2} n'existe pas.")
                click['text'] = click['text'] + 60000
        else:
            messagebox.showwarning("Erreur", "Tu n'as pas assez de clic")
    else:
        messagebox.showwarning("Erreur", f"Impossible, car la valeur est inférieure ou égale à 0.")

def ame_4():
    print('Persévérancee')
    if float(click['text']) > 0:
        if float(click['text']) >= 65000:
            click['text'] = float(click['text']) - 65000
                        # Vérifier si le fichier existe
            if os.path.exists(file_path2):
                # Lire le contenu du fichier et modifier la ligne 11
                with open(file_path2, 'r', encoding='utf-8') as file:
                    lines = file.readlines()

                # Vérifier si la ligne 11 existe
                if len(lines) >= 1:
                    try:
                        # Convertir le contenu de la ligne 11 en entier
                        current_value = int(lines[0].strip())  # Ligne 11 correspond à l'index 10
                        new_value = current_value + 1  # Ajouter 1

                        # Modifier la ligne 11 avec la nouvelle valeur
                        lines[0] = str(new_value)  # Convertir en chaîne et ajouter un saut de ligne

                        # Écrire le contenu modifié dans le fichier
                        with open(file_path2, 'w', encoding='utf-8') as file:
                            file.writelines(lines)

                        messagebox.showwarning("Âme", f"Âme de Persévérance Obtenue")
                        ame = open('obtain.soul','r')
                        obtain = ame.read()
                        print('obtain.soul : ', obtain)
                        ame.close()
                    except ValueError:
                        messagebox.showwarning("Erreur", "Erreur : La ligne 1 ne contient pas un nombre valide.")
                else:
                    messagebox.showwarning("Erreur", "Le fichier ne contient pas assez de lignes.")
            else:
                messagebox.showwarning("Erreur", f"Le fichier {file_path2} n'existe pas.")
                click['text'] = click['text'] + 65000
        else:
            messagebox.showwarning("Erreur", "Tu n'as pas assez de clic")
    else:
        messagebox.showwarning("Erreur", f"Impossible, car la valeur est inférieure ou égale à 0.")          

def ame_5():
    print('Gentillesse')
    if float(click['text']) > 0:
        if float(click['text']) >= 75000:
            click['text'] = float(click['text']) - 75000
                        # Vérifier si le fichier existe
            if os.path.exists(file_path2):
                # Lire le contenu du fichier et modifier la ligne 11
                with open(file_path2, 'r', encoding='utf-8') as file:
                    lines = file.readlines()

                # Vérifier si la ligne 11 existe
                if len(lines) >= 1:
                    try:
                        # Convertir le contenu de la ligne 11 en entier
                        current_value = int(lines[0].strip())  # Ligne 11 correspond à l'index 10
                        new_value = current_value + 1  # Ajouter 1

                        # Modifier la ligne 11 avec la nouvelle valeur
                        lines[0] = str(new_value)  # Convertir en chaîne et ajouter un saut de ligne

                        # Écrire le contenu modifié dans le fichier
                        with open(file_path2, 'w', encoding='utf-8') as file:
                            file.writelines(lines)

                        messagebox.showwarning("Âme", f"Âme de Gentillesse Obtenue")
                        ame = open('obtain.soul','r')
                        obtain = ame.read()
                        print('obtain.soul : ', obtain)
                        ame.close()
                    except ValueError:
                        messagebox.showwarning("Erreur", "Erreur : La ligne 1 ne contient pas un nombre valide.")
                else:
                    messagebox.showwarning("Erreur", "Le fichier ne contient pas assez de lignes.")
            else:
                messagebox.showwarning("Erreur", f"Le fichier {file_path2} n'existe pas.")
                click['text'] = click['text'] + 75000
        else:
            messagebox.showwarning("Erreur", "Tu n'as pas assez de clic")
    else:
        messagebox.showwarning("Erreur", f"Impossible, car la valeur est inférieure ou égale à 0.")           

def ame_6():
    print('Justice')
    if float(click['text']) > 0:
        if float(click['text']) >= 100000:
            click['text'] = float(click['text']) - 100000
                        # Vérifier si le fichier existe
            if os.path.exists(file_path2):
                # Lire le contenu du fichier et modifier la ligne 11
                with open(file_path2, 'r', encoding='utf-8') as file:
                    lines = file.readlines()

                # Vérifier si la ligne 11 existe
                if len(lines) >= 1:
                    try:
                        # Convertir le contenu de la ligne 11 en entier
                        current_value = int(lines[0].strip())  # Ligne 11 correspond à l'index 10
                        new_value = current_value + 1  # Ajouter 1

                        # Modifier la ligne 11 avec la nouvelle valeur
                        lines[0] = str(new_value)  # Convertir en chaîne et ajouter un saut de ligne

                        # Écrire le contenu modifié dans le fichier
                        with open(file_path2, 'w', encoding='utf-8') as file:
                            file.writelines(lines)

                        messagebox.showwarning("Âme", f"Âme de Justice Obtenue")
                        ame = open('obtain.soul','r')
                        obtain = ame.read()
                        print('obtain.soul : ', obtain)
                        ame.close()
                    except ValueError:
                        messagebox.showwarning("Erreur", "Erreur : La ligne 1 ne contient pas un nombre valide.")
                else:
                    messagebox.showwarning("Erreur", "Le fichier ne contient pas assez de lignes.")
            else:
                messagebox.showwarning("Erreur", f"Le fichier {file_path2} n'existe pas.")
                click['text'] = click['text'] + 100000
        else:
            messagebox.showwarning("Erreur", "Tu n'as pas assez de clic")
    else:
        messagebox.showwarning("Erreur", f"Impossible, car la valeur est inférieure ou égale à 0.")           
    

# Ouverture Shop avec sa fenêtre

def openshop():
    print("SHOP OUVERT")
    pygame.mixer.music.unload
    pygame.mixer.music.load("media/shop.mp3")
    pygame.mixer.music.play(-1)
    




    underclickershop=Toplevel()
    underclickershop.title('UNDERCLICKER V1.0.1 : SHOP')
    wx = underclickershop.winfo_screenwidth() // 2 - 0
    wy = underclickershop.winfo_screenheight() // 2 - 350
    underclickershop.geometry(f'480x640+{wx}+{wy}')
    underclickershop.resizable(width = False, height = False)
    underclickershop['bg'] = 'black'

    # Boutton pour transformer les click en GOLD sur UNDERTALE

    bouttongold = Button(underclickershop, text='10 Click = 1 GOLD', fg='white', bg='black', command=ajoutgold)
    bouttongold['font']=('Determination Mono Web', 18)
    bouttongold.place(x=0, y=0, width=480, height=90)

    # Délimitation Undertale et Upgrade

    delimitation = Label(underclickershop, text="---------------------------------------------------------------", fg='white', bg='black')
    delimitation['font']=('Determination Mono Web', 20)
    delimitation.place(x=-5, y=80)

    # Bouton Upgrade +0.25 : Bâton

    bouttonupgrade1 = Button(underclickershop, text="Bâton de Frisk : +0.25 \n tout les 5sec (10 Click)", fg='white', bg='black', command=baton)
    bouttonupgrade1['font']=('Determination Mono Web', 13)
    bouttonupgrade1.place(x=0, y=115, width=240, height=90)

    # Bouton Upgrade +0.75 : Couteau en plastique

    bouttonupgrade2 = Button(underclickershop, text="Couteau en plastique : +0.75 \n tout les 10sec (50 Click)", fg='white', bg='black', command=toy)
    bouttonupgrade2['font']=('Determination Mono Web', 12)
    bouttonupgrade2.place(x=240, y=115, width=240, height=90)

    # Bouton Upgrade +1.50 : Ballerine

    bouttonupgrade3 = Button(underclickershop, text="Ballerine : +1.50 \n tout les 20sec (500 Click)", fg='white', bg='black', command=balle)
    bouttonupgrade3['font']=('Determination Mono Web', 12)
    bouttonupgrade3.place(x=0, y=205, width=240, height=90)

    # Bouton Upgrade +2.50 : Poêle

    bouttonupgrade4 = Button(underclickershop, text="Poêle : +2.50 \n tout les 20sec (1000 Click)", fg='white', bg='black', command=poele)
    bouttonupgrade4['font']=('Determination Mono Web', 12)
    bouttonupgrade4.place(x=240, y=205, width=240, height=90)

    # Bouton Upgrade +4.50 : Dague émoussée

    bouttonupgrade5 = Button(underclickershop, text="Dague Émoussée : +4.50 \n tout les 20sec (1500 Click)", fg='white', bg='black', command=dague)
    bouttonupgrade5['font']=('Determination Mono Web', 12)
    bouttonupgrade5.place(x=0, y=295, width=240, height=90)

    # Bouton Upgrade +10 : Vrai Couteau

    bouttonupgrade5 = Button(underclickershop, text="Vrai Couteau : +10 \n tout les 60sec (10000 Click)", fg='white', bg='black', command=vrai)
    bouttonupgrade5['font']=('Determination Mono Web', 12)
    bouttonupgrade5.place(x=240, y=295, width=240, height=90)

    



    #----------------| Délimitation Shop et Bouton |-----------------------------------------------------------------

    def tuer():
        pygame.mixer.music.unload
        pygame.mixer.music.load("media\\music1.mp3")
        pygame.mixer.music.play(-1)
        underclickershop.destroy()
        print("fenetre fermer")



    # Bouton âme

    bouttoname_shop = Button(underclickershop, text='Âme', fg='white', bg='black', command=opename)
    bouttoname_shop['font']=('Determination Mono Web', 20)
    bouttoname_shop.place(x=0, y=455, width=480, height=100)

    # Bouton pour accèder au HOME

    bouttonhome_shop = Button(underclickershop, text='HOME', fg='white', bg='black', command=tuer)
    bouttonhome_shop['font']=('Determination Mono Web', 20)
    bouttonhome_shop.place(x=0, y=545, width=240, height=100)

    

    # Bouton pour accèder au SHOP

    bouttonshop_shop = Button(underclickershop, text='SHOP', fg='white', bg='black')
    bouttonshop_shop['font']=('Determination Mono Web', 20)
    bouttonshop_shop.place(x=240,y=545, width=240, height=100)



    # Ajout des clic auto +0.25



def baton():
    global timer_running_baton  # Utiliser une variable globale pour contrôler le minuteur
    if float(click['text']) > 0:
        if float(click['text']) >= 10:
            click['text'] = float(click['text']) - 10
            print("baton acheter")
            if not timer_running_baton:  # Si le timer n'est pas déjà en cours
                timer_running_baton = True
                ajouter_toutes_les_5_secondes()
    else:
        messagebox.showwarning("Erreur", "Tu n'as pas assez de clic !")

def ajouter_toutes_les_5_secondes():
    global timer_running_baton
    # Ajoute 0.25 à click['text']
    click['text'] = float(click['text']) + 0.25
    # Appelle cette fonction à nouveau après 5000 millisecondes (5 secondes)
    if timer_running_baton:  # Vérifie si le timer est toujours en cours
        click.after(5000, ajouter_toutes_les_5_secondes)
    else:
        timer_running_baton = False  # Arrête le timer si nécessaire

# def couteau en plastique

def toy():
    global timer_running_toy  # Utiliser une variable globale pour contrôler le minuteur
    if float(click['text']) > 0:
        if float(click['text']) >= 50:
            click['text'] = float(click['text']) - 50
            print("couteau jouet acheter")
            if not timer_running_toy:  # Si le timer n'est pas déjà en cours
                timer_running_toy = True
                ajouter_toutes_les_10_secondes()
    else:
        messagebox.showwarning("Erreur", "Tu n'as pas assez de clic !")

def ajouter_toutes_les_10_secondes():
    global timer_running_toy
    # Ajoute 0.75 à click['text']
    click['text'] = float(click['text']) + 0.75
    # Met à jour le texte du bouton
    click.config(text=str(click['text']))
    # Appelle cette fonction à nouveau après 10000 millisecondes (10 secondes)
    if timer_running_toy:  # Vérifie si le timer est toujours en cours
        click.after(10000, ajouter_toutes_les_10_secondes)
    else:
        timer_running_toy = False  # Arrête le timer si nécessaire

# def poele

def poele():
    global timer_running_poele  # Utiliser une variable globale pour contrôler le minuteur
    if float(click['text']) > 0:
        if float(click['text']) >= 1000:
            click['text'] = float(click['text']) - 1000
            print("poele acheter")
            if not timer_running_poele:  # Si le timer n'est pas déjà en cours
                timer_running_poele = True
                ajouter_toutes_les_20_secondes_poele()
    else:
        messagebox.showwarning("Erreur", "Tu n'as pas assez de clic !")

def ajouter_toutes_les_20_secondes_poele():
    global timer_running_poele
    # Ajoute 2.50 à click['text']
    click['text'] = float(click['text']) + 2.50
    # Met à jour le texte du bouton
    click.config(text=str(click['text']))
    # Appelle cette fonction à nouveau après 20000 millisecondes (20 secondes)
    if timer_running_poele:  # Vérifie si le timer est toujours en cours
        click.after(20000, ajouter_toutes_les_20_secondes_poele)
    else:
        timer_running_poele = False  # Arrête le timer si nécessaire

# def ballerine

def balle():
    global timer_running_balle  # Utiliser une variable globale pour contrôler le minuteur
    if float(click['text']) > 0:
        if float(click['text']) >= 500:
            click['text'] = float(click['text']) - 500
            print("balle acheter")
            if not timer_running_balle:  # Si le timer n'est pas déjà en cours
                timer_running_balle = True
                ajouter_toutes_les_20_secondes_balle()
    else:
        messagebox.showwarning("Erreur", "Tu n'as pas assez de clic !")

def ajouter_toutes_les_20_secondes_balle():
    global timer_running_balle
    # Ajoute 1.50 à click['text']
    click['text'] = float(click['text']) + 1.50
    # Met à jour le texte du bouton
    click.config(text=str(click['text']))
    # Appelle cette fonction à nouveau après 20000 millisecondes (20 secondes)
    if timer_running_balle:  # Vérifie si le timer est toujours en cours
        click.after(20000, ajouter_toutes_les_20_secondes_balle)
    else:
        timer_running_balle = False

# def dague

def dague():
    global timer_running_dague  # Utiliser une variable globale pour contrôler le minuteur
    if float(click['text']) > 0:
        if float(click['text']) >= 1500:  # Correction de la condition
            click['text'] = float(click['text']) - 1500
            print("couteau acheter")
            if not timer_running_dague:  # Si le timer n'est pas déjà en cours
                timer_running_dague = True
                ajouter_toutes_les_20_secondes_dague()
    else:
        messagebox.showwarning("Erreur", "Tu n'as pas assez de clic !")

def ajouter_toutes_les_20_secondes_dague():
    global timer_running_dague
    # Ajoute 4.50 à click['text']
    click['text'] = float(click['text']) + 4.50
    # Met à jour le texte du bouton
    click.config(text=str(click['text']))
    # Appelle cette fonction à nouveau après 20000 millisecondes (20 secondes)
    if timer_running_dague:  # Vérifie si le timer est toujours en cours
        click.after(20000, ajouter_toutes_les_20_secondes_dague)
    else:
        timer_running_dague = False

# def vrai couteau

def vrai():
    global timer_running_vrai  # Utiliser une variable globale pour contrôler le minuteur
    if float(click['text']) > 0:
        if float(click['text']) >= 10000:  # Correction de la condition
            click['text'] = float(click['text']) - 10000
            print("vrai couteau acheter")
            if not timer_running_vrai:  # Si le timer n'est pas déjà en cours
                timer_running_vrai = True
                ajouter_toutes_les_60_secondes_vrai()
    else:
        messagebox.showwarning("Erreur", "Tu n'as pas assez de clic !")

def ajouter_toutes_les_60_secondes_vrai():
    global timer_running_vrai
    # Ajoute 10 à click['text']
    click['text'] = float(click['text']) + 10
    # Met à jour le texte du bouton
    click.config(text=str(click['text']))
    # Appelle cette fonction à nouveau après 60000 millisecondes (60 secondes)
    if timer_running_vrai:  # Vérifie si le timer est toujours en cours
        click.after(60000, ajouter_toutes_les_60_secondes_vrai)
    else:
        timer_running_vrai = False


# Ajout du gold sur UNDERTALE

def ajoutgold():
    if click['text'] > 0:
        if click['text'] >= 10:
            click['text'] -= 10  # Soustraire 10
            
            # Vérifier si le fichier existe
            if os.path.exists(file_path):
                # Lire le contenu du fichier et modifier la ligne 11
                with open(file_path, 'r', encoding='utf-8') as file:
                    lines = file.readlines()

                # Vérifier si la ligne 11 existe
                if len(lines) >= 11:
                    try:
                        # Convertir le contenu de la ligne 11 en entier
                        current_value = int(lines[10].strip())  # Ligne 11 correspond à l'index 10
                        new_value = current_value + 1  # Ajouter 1

                        # Modifier la ligne 11 avec la nouvelle valeur
                        lines[10] = str(new_value) + '\n'  # Convertir en chaîne et ajouter un saut de ligne

                        # Écrire le contenu modifié dans le fichier
                        with open(file_path, 'w', encoding='utf-8') as file:
                            file.writelines(lines)

                        messagebox.showwarning("Erreur", f"La ligne 11 a été modifiée. Nouvelle valeur : {new_value}")
                        print("Or Ajouter à Undertale")
                    except ValueError:
                        messagebox.showwarning("Erreur", "Erreur : La ligne 11 ne contient pas un nombre valide.")
                else:
                    messagebox.showwarning("Erreur", "Le fichier ne contient pas assez de lignes.")
            else:
                messagebox.showwarning("Erreur", f"Le fichier {file_path} n'existe pas.")
                click['text'] = click['text'] + 10
        else:
            messagebox.showwarning("Erreur", "Impossible de soustraire 10, car la valeur est inférieure à 10.")
    else:
        messagebox.showwarning("Erreur", f"Impossible, car la valeur est inférieure ou égale à 0.")

    
def secret():
    click['text'] = int(click['text']) + 9999999999
    print("SECRET activé ! +9999999999")
    messagebox.showwarning("HOI!!!", "H0I!!! TOI A DÉBLOKÉ 9 BILLYON DE CLICKS!!! !!! !!! 🎉🎉🎉 TEM FIER!!!")
# Ajout des clic au compteur

def Plus():
    click['text'] = click['text'] + 1
    print("Tu as cliquée")
    

# Fenêtre principal

underclickerhome.title('UNDERCLICKER V1.0.1 : HOME')
print('test')

# Icone du jeux pour les fenêtres

photo = PhotoImage(file="image\\icon.png")
underclickerhome.iconphoto(True, photo)



# Image pour le bouton

soul = Image.open("image\\soul.png").resize((171,177))
soul = ImageTk.PhotoImage(soul)

# Taille et fond de la fenêtre Principal

wx = underclickerhome.winfo_screenwidth() // 2 - 200
wy = underclickerhome.winfo_screenheight() // 2 - 350
underclickerhome.geometry(f'480x640+{wx}+{wy}')
underclickerhome.resizable(width = False, height = False)
underclickerhome['bg'] ='black'

# Image du titre

titreimage = Image.open("image\\wtitlefond.png").resize((480,110))
titreimage = ImageTk.PhotoImage(titreimage)

titremenuimage = Label(underclickerhome, image=titreimage, bd=0)
titremenuimage.pack(pady=20)
titremenuimage.place(x=0, y=0)

# Label pour le nombre de click faits
 
print('clic')
click = Label(underclickerhome, text=click, fg='white', bg='black', bd=1)
click['font']=('Determination Mono Web', 20)
click.place(x=0, y=500)

# Bouton principal pour gagner des click

bouttonsoulclick = Button(underclickerhome, image=soul, borderwidth=0, highlightthickness=0, bd=0, command=Plus)
bouttonsoulclick.pack(pady=20)
bouttonsoulclick.place(x=152, y=220)

#Bouton pour accèder au HOME

bouttonhome = Button(underclickerhome, text='QUIT', fg='white', bg='black', command=underclickerhome.destroy)
bouttonhome['font']=('Determination Mono Web', 20)
bouttonhome.place(x=0, y=545, width=240, height=100)

# Bouton pour accèder au SHOP

bouttonshop = Button(underclickerhome, text='SHOP', fg='white', bg='black', command=openshop)
bouttonshop['font']=('Determination Mono Web', 20)
bouttonshop.place(x=240,y=545, width=240, height=100)

# Bouton debug secret

bouttonsecret = Button(underclickerhome, image=tem, borderwidth=0, highlightthickness=0, bd=0, command=secret)
bouttonsecret.pack(pady=20)
bouttonsecret.place(x=420, y=620)


underclickerhome.mainloop()