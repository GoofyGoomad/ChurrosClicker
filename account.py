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
            churros = float((f.readline()))
            v.User.churros = churros
            v.User.update_churros_score()
            
            grab_value(f, v.User.churros)
            f.readline() # Skip first click
            v.User.first_click = eval(f"{str(f.readline())}")
            f.readline()
            v.User.hundred_clicks = eval(f"{str(f.readline())}")
            grab_value(f, v.User.magic_churros)
            f.readline() # Skip name
            f.readline() # Skip name
            grab_value(f, v.User.real_churros)
            f.readline()
            v.User.thousand_clicks = eval(f"{str(f.readline())}")
            f.readline()
            f.readline()
            
            v.CinammonSugar.grab_from_file(f)
            v.ChocDip.grab_from_file(f)
            
            v.ChurrosDuplicator.grab_from_file(f)
            v.Chef.grab_from_file(f)
            v.AutoFryer.grab_from_file(f)
            v.ChurrosTree.grab_from_file(f)
            v.ChurrosBank.grab_from_file(f)
            v.PlanetChurros.grab_from_file(f)
            v.ChurrosQuantamSynthesiser.grab_from_file(f)
            v.ChurrosTerminal.grab_from_file(f)
            
            v.WhiteChocDip.grab_from_file(f)
            v.SlicedBananas.grab_from_file(f)
            v.Strawberries.grab_from_file(f)
            v.ChocolateFilledChurros.grab_from_file(f)
    else:
        save_progress()

def save_progress():
    name = v.User.name
    
    if os.path.exists(f"accounts/{name}.txt"):
        os.remove(f"accounts/{name}.txt")
    with open(f"accounts/{name}.txt", "a") as f:
            f.write(name)
            f.write("\n" + str(v.User.churros))
            
            write_to_file(f, v.User)
            
            v.CinammonSugar.write_to_file(f)
            v.ChocDip.write_to_file(f)
            
            v.ChurrosDuplicator.write_to_file(f)
            v.Chef.write_to_file(f)
            v.AutoFryer.write_to_file(f)
            v.ChurrosTree.write_to_file(f)
            v.ChurrosBank.write_to_file(f)
            v.PlanetChurros.write_to_file(f)
            v.ChurrosQuantamSynthesiser.write_to_file(f)
            v.ChurrosTerminal.write_to_file(f)
            
            v.WhiteChocDip.write_to_file(f)
            v.SlicedBananas.write_to_file(f)
            v.Strawberries.write_to_file(f)
            v.ChocolateFilledChurros.write_to_file(f)

def grab_value(f, theobject):
    f.readline()
    theobject = float(f.readline())

def write_to_file(f, theobject):
    for attr in dir(theobject): 
        if not callable(getattr(theobject, attr)) and not attr.startswith("__"): # Gotten from https://stackoverflow.com/a/1398059
            print(str(attr))
            value = getattr(theobject, attr)
            
            f.write("\n" + attr)
            f.write("\n" + str(value))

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
    