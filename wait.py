import tkinter as tk
from pygame import mixer

class LoadingAnimation:
    def __init__(self, wait):
        self.wait = wait
        self.canvas = tk.Canvas(wait, width=400, height=400, bg="black")
        self.canvas.pack()

        # Ajouter le texte
        self.label = tk.Label(wait, text="Chargement de UNCERCLICKER V1.0.1, Veuillez Patienter", bg="black", fg="white", font=("Determination Mono Web", 12))
        self.label.pack()

        # Ajouter l'icône à la fenêtre
        self.wait.iconbitmap("image\\icon.ico")  # Assurez-vous d'avoir 'icone.ico' dans le même répertoire


        self.pixel_positions = [(160, 180), (180, 180), (200, 180), (160, 200), (200, 200), (160, 220), (180, 220), (200, 220)]
        self.pixels = [self.canvas.create_rectangle(x, y, x+20, y+20, fill="white", outline="white") for x, y in self.pixel_positions]
        self.current_step = 0
        self.animate()

        # Initialiser le mixer de pygame et jouer la musique d'ambiance
        mixer.init()
        mixer.music.load("media\\wait.mp3")
        mixer.music.play(-1)

    def animate(self):
        # Reset the fill of all pixels
        for pixel in self.pixels:
            self.canvas.itemconfig(pixel, fill="white")

        # Change the fill of the current pixel to a different color
        self.canvas.itemconfig(self.pixels[self.current_step], fill="red")

        # Move to the next step
        self.current_step = (self.current_step + 1) % len(self.pixels)

        # Repeat after 300ms
        self.wait.after(300, self.animate)

wait = tk.Tk()
wait.title("UNDERCLICKER V1.0.1 : Chargement...")
wait.resizable(width = False, height = False)
app = LoadingAnimation(wait)
wait.mainloop()
