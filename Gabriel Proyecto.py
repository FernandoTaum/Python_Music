import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import pygame
import os

# --- Configuración de Audio ---
pygame.mixer.init()

# Variables globales para control
lista_rutas = []  # Guarda las rutas completas de los archivos

def cargar_musica():
    archivos = filedialog.askopenfilenames(filetypes=[("Audio", "*.mp3 *.wav")])
    if archivos:
        for ruta in archivos:
            if ruta not in lista_rutas:
                lista_rutas.append(ruta)
                playlist.insert(tk.END, os.path.basename(ruta))
        lbl_estado.config(text="Canciones añadidas", fg="#3498db")

def reproducir_seleccionada():
    try:
        indice = playlist.curselection()[0]
        ruta_cancion = lista_rutas[indice]
        pygame.mixer.music.load(ruta_cancion)
        pygame.mixer.music.play()
        lbl_cancion.config(text=f"🎵 {os.path.basename(ruta_cancion)}")
        lbl_estado.config(text="Estado: Reproduciendo", fg="#2ecc71")
    except IndexError:
        messagebox.showwarning("Atención", "Por favor, selecciona una canción de la lista primero.")

def pausar():
    pygame.mixer.music.pause()
    lbl_estado.config(text="Estado: En pausa", fg="#f1c40f")

def reanudar():
    pygame.mixer.music.unpause()
    lbl_estado.config(text="Estado: Reproduciendo", fg="#2ecc71")

def detener():
    pygame.mixer.music.stop()
    lbl_estado.config(text="Estado: Detenido", fg="#e74c3c")

def borrar_lista():
    playlist.delete(0, tk.END)
    lista_rutas.clear()
    detener()
    lbl_cancion.config(text="Lista vacía")

def ajustar_volumen(valor):
    vol = float(valor) / 100
    pygame.mixer.music.set_volume(vol)

# --- Interfaz Gráfica ---
root = tk.Tk()
root.title("Gabrielito Reproductor de Música")
root.geometry("500x600")
root.configure(bg="#121212")

estilo_fuente = ("Segoe UI", 10, "bold")

# 1. Título y Visualización
lbl_cancion = tk.Label(root, text="Sube tu música", bg="#121212", fg="#00ffcc", 
                       font=("Segoe UI", 12, "bold"), pady=15)
lbl_cancion.pack()

# 2. Lista de Reproducción (Playlist) con Scrollbar
frame_lista = tk.Frame(root, bg="#121212")
frame_lista.pack(pady=5, padx=20, fill="both", expand=True)

scrollbar = tk.Scrollbar(frame_lista, orient="vertical")
playlist = tk.Listbox(frame_lista, bg="#1e1e1e", fg="#ffffff", selectbackground="#00ffcc", 
                      selectforeground="#121212", font=("Segoe UI", 10), 
                      borderwidth=0, yscrollcommand=scrollbar.set)

scrollbar.config(command=playlist.yview)
scrollbar.pack(side="right", fill="y")
playlist.pack(side="left", fill="both", expand=True)

# 3. Estado y Controles
lbl_estado = tk.Label(root, text="Estado: Listo", bg="#121212", fg="#95a5a6", font=estilo_fuente)
lbl_estado.pack(pady=10)

frame_controles = tk.Frame(root, bg="#121212")
frame_controles.pack(pady=10)

# Botones principales
btn_play = tk.Button(frame_controles, text="▶ PLAY", command=reproducir_seleccionada, 
                     bg="#2ecc71", fg="white", width=12, relief="flat", font=estilo_fuente)
btn_play.grid(row=0, column=0, padx=5, pady=5)

btn_stop = tk.Button(frame_controles, text="⏹ STOP", command=detener, 
                     bg="#e74c3c", fg="white", width=12, relief="flat", font=estilo_fuente)
btn_stop.grid(row=0, column=1, padx=5, pady=5)

btn_pause = tk.Button(frame_controles, text="⏸ PAUSA", command=pausar, 
                      bg="#f1c40f", fg="white", width=12, relief="flat", font=estilo_fuente)
btn_pause.grid(row=1, column=0, padx=5, pady=5)

btn_resume = tk.Button(frame_controles, text="⏯ RESUME", command=reanudar, 
                       bg="#3498db", fg="white", width=12, relief="flat", font=estilo_fuente)
btn_resume.grid(row=1, column=1, padx=5, pady=5)

# Botones de gestión de archivos
btn_cargar = tk.Button(root, text="➕ Añadir Canciones", command=cargar_musica, 
                       bg="#555555", fg="white", width=30, relief="flat")
btn_cargar.pack(pady=5)

btn_clear = tk.Button(root, text="🗑 Limpiar Lista", command=borrar_lista, 
                        bg="#333333", fg="#ff4d4d", width=30, relief="flat")
btn_clear.pack(pady=5)

# 4. Control de Volumen
tk.Label(root, text="VOLUMEN", bg="#121212", fg="#00ffcc", font=("Segoe UI", 8, "bold")).pack(pady=(15, 0))
slider_volumen = ttk.Scale(root, from_=0, to=100, orient="horizontal", command=ajustar_volumen)
slider_volumen.set(70)
slider_volumen.pack(pady=10, padx=80, fill="x")

root.mainloop()