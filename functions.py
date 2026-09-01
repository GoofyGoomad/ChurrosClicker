import tkinter as tk
import variables as v

"""
Functions used for app logic and modularisation
"""

def add_img(image):
    tk_img = tk.PhotoImage(file=r"assets\\" + image + ".png").subsample(2)
    return tk_img

def change_img(click_img):
    from build import churros_button
    churros_button.config(image=click_img)
    churros_button.image = click_img

    
def popupmsg(msg, title):
    from build import window
    popup = tk.Toplevel(window)
    popup.wm_title(title)
    label = tk.Label(popup, text=msg)
    label.pack(side="top", fill="y", pady=10)
    close_button = tk.Button(popup, text="Yes, my churros lord.", command = popup.destroy)
    close_button.pack()

def update_text():
    from build import window, churros_label
    
    churros_label.config(text=f"Churros: {v.User.churros}")


"""
Functions for Tkinter button commands
"""

def sacrifice_popup():
    from build import window
    
    magic_churros = int(round((v.User.churros / 10000)))
    
    popup = tk.Toplevel(window)
    popup.wm_title("Sacrifice Churros")
    label = tk.Label(popup, text=f"Are you sure you want to sacrifice your churros for {magic_churros} magic churros?")
    label.pack(side="top", fill="y", pady=10)
    sacrifice_button = tk.Button(popup, text="Do It.", command=sacrifice)
    sacrifice_button.pack()
    close_button = tk.Button(popup, text="Cancel", command = popup.destroy)
    close_button.pack()

def sacrifice():
    from build import window
    
    v.User.magic_churros += int(round((v.User.churros / 10000)))
    username = v.User.name
    magic_churros = v.User.magic_churros
    
    v.User.churros = 0
    v.User.update_churros_score()
    
    v.CinammonSugar.reset()
    v.ChocDip.reset()
    
    v.ChurrosDuplicator.reset()
    v.Chef.reset()
    v.AutoFryer.reset()
    v.ChurrosTree.reset()
    v.ChurrosBank.reset()
    v.PlanetChurros.reset()
    v.ChurrosQuantamSynthesiser.reset()
    v.ChurrosTerminal.reset()

def create_user():
    #text_input = 
    print("filler")

def churros_click():
    from build import churros_label, churros_and_dip_img, diamond_churros_img, churros_button
    v.User.churros += ((1 + (v.CinammonSugar.yields + v.ChocDip.yields)) * v.User.magic_churros)
    v.User.total_cps += ((1 + (v.CinammonSugar.yields + v.ChocDip.yields)) * v.User.magic_churros)
    churros_label.config(text=f"Churros: {v.User.churros}")
    #churros_button.config(bg="salmon")
    
    if v.User.churros == 1:
        if v.User.first_click == False:
            popupmsg("Embark on your churros journey.", "You have 1 churros, now make more!")
            v.User.first_click = True
    if v.User.churros >= 100:
        if v.User.hundred_clicks == False:
            change_img(churros_and_dip_img)
            popupmsg("Take this dip to help you on your churros journey", "You now have 100 churros!")
            v.User.hundred_clicks = True
    if v.User.churros >= 1000:
        if v.User.thousand_clicks == False:
            change_img(diamond_churros_img)
            popupmsg("Churros are better than diamonds, but diamond churros are better than both.", "You now have 1000 churros!")
            v.User.thousand_clicks = True

# Define the buy_auto_clicker_ function
def buy_churrosduplicator():
    from build import churros_label, churrosduplicator_label
    if v.User.churros >= v.ChurrosDuplicator.upgrade_cost: # Check if the player has enough churros to buy an auto clicker
        v.User.churros -= v.ChurrosDuplicator.upgrade_cost # Subtract the cost of the auto clicker from the churros
        v.ChurrosDuplicator.level += 1 # Increase the auto clicker level by 1
        v.ChurrosDuplicator.upgrade_cost *= 1.5 # Double the cost of the auto clicker
        v.ChurrosDuplicator.upgrade_cost = int(round(v.ChurrosDuplicator.upgrade_cost))
        churros_label.config(text=f"Churros: {v.User.churros}") # Update the v.User.churros_label with the new churros
        churrosduplicator_label.config(text=f"Churros Duplicator: {v.ChurrosDuplicator.level} (Cost: {v.ChurrosDuplicator.upgrade_cost} churros)") # Update the v.auto_clicker_label with the new auto clicker level and cost

def buy_chef():
    #autoclicker_increment("Chef")
    from build import churros_label, chef_label
    if v.User.churros >= v.Chef.upgrade_cost:
        v.User.churros -= v.Chef.upgrade_cost
        v.Chef.level += 1
        v.Chef.upgrade_cost *= 1.5
        v.Chef.upgrade_cost = int(round(v.Chef.upgrade_cost))
        churros_label.config(text=f"Churros: {v.User.churros}")
        chef_label.config(text=f"Chef: {v.Chef.level} (Cost: {v.Chef.upgrade_cost} churros)")
    
# Define the buy_cinammonsugar function
def buy_cinammonsugar():
    #global churros, click_level, click_upgrade_cost # Access the global churros, click_modifier, and click_upgrade_cost variables
    from build import churros_label, cinammonsugar_label
    if v.User.churros >= v.CinammonSugar.upgrade_cost: # Check if the player has enough churros to buy click modifier 1
        v.User.churros -= v.CinammonSugar.upgrade_cost # Subtract the cost of click modifier 1 from the churros
        v.CinammonSugar.level += 1 # Increase the click modifier by 1
        v.CinammonSugar.upgrade_cost *= 1.5 # Double the cost of click modifier 1
        v.CinammonSugar.upgrade_cost = int(round(v.CinammonSugar.upgrade_cost, 0))
        churros_label.config(text=f"Churros: {v.User.churros}") # Update the v.User.churros_label with the new churros
        cinammonsugar_label.config(text=f"Cinammon Sugar: {v.CinammonSugar.level} (Cost: {v.CinammonSugar.upgrade_cost} churros)") # Update the cinammonsugar_label with the new click modifier and cost

def buy_chocdip():
    from build import churros_label, chocdip_label
    if v.User.churros > v.ChocDip.upgrade_cost:
        v.User.churros -= v.ChocDip.upgrade_cost
        v.ChocDip.level += 1
        v.ChocDip.upgrade_cost *= 1.5
        v.ChocDip.upgrade_cost = int(round(v.ChocDip.upgrade_cost, 0))
        churros_label.config(text=f"Churros: {v.User.churros}")
        chocdip_label.config(text=f"Chocolate Dip: {v.ChocDip.level} (Cost: {v.ChocDip.upgrade_cost})")

import build as b