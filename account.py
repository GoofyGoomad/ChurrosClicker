import tkinter as tk
import variables as v
import os

def account_checker():
    v.User.name = username_input.get()
    name = v.User.name
    
    if os.path.exists(f"accounts/{name}.txt"):
        with open(f"accounts/{name}.txt") as f:
            name = str(f.readline())
            print(name)
            churros = str(f.readline())
            print(churros)
    else:
        with open(f"accounts/{name}.txt", "a") as f:
            f.write(name + "\n")
            f.write(str(v.User.churros) + "\n")
            
            write_to_file(f, v.User)
            
            write_to_file(f, v.CinammonSugar)
            write_to_file(f, v.ChocDip)
            
            write_to_file(f, v.ChurrosDuplicator)
            write_to_file(f, v.Chef)
            write_to_file(f, v.AutoFryer)
            write_to_file(f, v.ChurrosTree)
            write_to_file(f, v.ChurrosBank)
            write_to_file(f, v.PlanetChurros)
            write_to_file(f, v.ChurrosQuantamSynthesiser)
            write_to_file(f, v.ChurrosTerminal)

def write_to_file(f, theobject):
    for attr in dir(theobject): 
        if not callable(getattr(theobject, attr)) and not attr.startswith("__"): # Gotten from https://stackoverflow.com/a/1398059
            print(str(attr))
            value = getattr(theobject, attr)
            
            f.write(attr + "\n")
            f.write(str(value) + "\n")

def account_popup():
    from build import window
    global username_input
    popup = tk.Toplevel(window)
    popup.wm_title("Account")
    
    label = tk.Label(popup, text="Enter your username below to restore or save your game progress")
    label.grid(row = 1, column = 1)
    
    username_input = tk.Entry(popup)
    username_input.grid(row = 2, column = 1)
    
    submit_button = tk.Button(popup, text="Login/Register", command=account_checker)
    submit_button.grid(row = 3, column = 1)
    
    close_button = tk.Button(popup, text="Close", command = popup.destroy)
    close_button.grid(row = 20, column = 2)
    