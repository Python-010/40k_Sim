# ui.py
import turtle
import customtkinter as ctk

running = True
main_window = ctk.CTk()
main_window.geometry("600x500")
main_window.title("Main Window")
def stay_alive(window):
    global running
    window.update()
    if running:
        window.after(100, lambda: stay_alive(window))
    else:
        window.destroy()
stay_alive(main_window)