import time
import os
import subprocess
import psutil

x = 2
file_path2 = os.path.join('.\\obtain.soul')


while True:
    time.sleep(x)
    print("Test")

    with open(file_path2, 'r') as ame:
        obtain = ame.read().strip()  # .strip() pour enlever les retours à la ligne éventuels

    print('obtain.soul :', obtain)

    if obtain >= "6":
        print("Vous avez 6 âmes, lancement des crédits")

        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            try:
                if proc.info['cmdline'] and 'underclicker.py' in proc.info['cmdline']:
                    proc.terminate()
                    print(f"Processus {proc.pid} (underclicker.py) arrêté.")
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        
        # On remet le fichier à 0
        with open(file_path2, 'w') as ame:
            ame.write("0")

        subprocess.run(["python", "credit.py"])