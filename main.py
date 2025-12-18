import tkinter as tk 
from time import sleep
import winsound
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

BPM = 200
time_signature = [4, 4]
pulso_ms = int(60000 / BPM)
ToPlay = False
i = 0
bpm_var = None
tnum_var = None 
tdiv_var = None

def tocar():
    global ToPlay
    global i 
    
    if not ToPlay:
        return
    
    if i == 0:
        #toca som 1
        winsound.PlaySound(resource_path("sounds/high.wav"),winsound.SND_FILENAME | winsound.SND_ASYNC) 
    else: 
        #toca som 2    
        winsound.PlaySound(resource_path("sounds/low.wav"),winsound.SND_FILENAME | winsound.SND_ASYNC)
        
    i = (i + 1) % time_signature[0]
        
    window.after(pulso_ms, tocar)
            
def stop():
    global ToPlay
    ToPlay = False
    
def play():
    global ToPlay, i
    if not ToPlay:
        ToPlay = True
        i = 0 
        tocar()
        
def atualizarTempo():
    global BPM, pulso_ms, time_signature
    try:
        BPM = bpm_var.get()
        time_signature[0]= tnum_var.get()
        time_signature[1]= tdiv_var.get()
        
        if BPM <= 0:
            return
        
        
        pulso_ms = int(60000 / BPM)
        
        if time_signature[1] == 8:
            pulso_ms = pulso_ms // 2
        elif time_signature[1] == 16:
            pulso_ms = pulso_ms // 4
        elif time_signature[1] != 4:
            return

        i = 0  # reinicia compasso
        
    except:
        if time_signature[1] not in (4, 8, 16):
            pass  # ignora valores inválidos


window = tk.Tk()
window.title("Metronomo")
window.minsize(100,100)
window.resizable(False, False)
bpm_var = tk.IntVar(value=BPM)
tnum_var = tk.IntVar(value=time_signature[0])
tdiv_var = tk.IntVar(value=time_signature[1])

bpm_entry = tk.Entry(window, width= 3, textvariable=bpm_var)\
    .grid(row=0, column=0, padx=5)
    
time_num = tk.Entry(window,  width= 2, textvariable=tnum_var)\
    .grid(row=1, column=1, padx=5)
    
time_div = tk.Entry(window, width= 2, textvariable=tdiv_var)\
    .grid(row=2, column=1, padx=5)
    



play_button = tk.Button(window, text="Play",command=play)\
.grid(row=0, column=2, padx=5)

stop_button = tk.Button(window, text="Stop",command=stop)\
    .grid(row=1, column=2, padx=5)
    
tk.Button(window, text="Set BPM", command=atualizarTempo)\
    .grid(row=0, column=3, padx=5)
    
window.mainloop()




