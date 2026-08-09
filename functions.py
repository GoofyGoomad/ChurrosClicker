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

#def WhatIsContrib():
#    
"""
#THIS PROBABLY WILL NOT WORK
def blahautoclicker_increment(level, cps):
    from build import score_label, window
    if level > 0:
        v.User.score += 1
    score_label.config(text=f"Score: {v.User.score}")
    if level > 0:
        wait_time = int(1000 / (level * cps))
    else:
        wait_time = 1000
    window.after(wait_time, blahautoclicker_increment)
"""

    
def popupmsg(msg, title):
    from build import window
    popup = tk.Toplevel(window)
    popup.wm_title(title)
    label = tk.Label(popup, text=msg)
    label.pack(side="top", fill="y", pady=10)
    close_button = tk.Button(popup, text="Yes, my churros lord.", command = popup.destroy)
    close_button.pack()

"""
Functions for Tkinter button commands
"""

def churros_click():
    from build import score_label, churros_and_dip_img, diamond_churros_img
    v.User.score += (v.CinammonSugar.level * v.CinammonSugar.c_amount) + (v.ChocDip.level * v.ChocDip.c_amount)
    score_label.config(text=f"Score: {v.User.score}")
    
    if v.User.score == 1:
        if v.User.first_click == 0:
            popupmsg("Embark on your churros journey.", "You have 1 churros, now make more!")
            v.User.first_click = 1
    elif v.User.score >= 10 and v.User.score < 20:
        change_img(churros_and_dip_img)
        if v.User.ten_clicks == 0:
            #v.User.ten_clicks = True
            popupmsg("Take this dip to help you on your churros journey", "You now have 10 churros!")
            v.User.ten_clicks = 1
    elif v.User.score >= 20:
        change_img(diamond_churros_img)
        if v.User.twenty_clicks == 0:
            popupmsg("Churros are better than diamonds, but diamond churros are better than both.", "You now have 20 churros!")
            v.User.twenty_clicks = 1

def chef_increment():
    v.Chef.blahautoclicker_increment()
    """
    from build import score_label, window
    if v.Chef.level > 0:
        v.User.score += 1
    score_label.config(text=f"Score: {v.User.score}")
    if v.Chef.level > 0:
        wait_time = int(1000 / (v.Chef.level * v.Chef.cps))
    else:
        wait_time = 1000
    window.after(wait_time, chef_increment)
    """
    
def churrosduplicator_increment():
    v.ChurrosDuplicator.blahautoclicker_increment()
    """
    from build import score_label, window
    if v.ChurrosDuplicator.level > 0:
        v.User.score += 1
    score_label.config(text=f"Score: {v.User.score}")
    if v.ChurrosDuplicator.level > 0:
        wait_time = int(1000 / (v.ChurrosDuplicator.level * v.ChurrosDuplicator.cps))
    else:
        wait_time = 1000
    window.after(wait_time, auto_clicker_increment)
    """

# Define the buy_auto_clicker_ function
def buy_churrosduplicator():
    #global score, ChurrosDuplicator.level, ChurrosDuplicator.upgrade_cost # Access the global score, v.ChurrosDuplicator.level, and v.ChurrosDuplicator.upgrade_cost variables
    from build import score_label, churrosduplicator_label
    if v.User.score >= v.ChurrosDuplicator.upgrade_cost: # Check if the player has enough score to buy an auto clicker
        v.User.score -= v.ChurrosDuplicator.upgrade_cost # Subtract the cost of the auto clicker from the score
        v.ChurrosDuplicator.level += 1 # Increase the auto clicker level by 1
        v.ChurrosDuplicator.upgrade_cost *= 1.5 # Double the cost of the auto clicker
        v.ChurrosDuplicator.upgrade_cost = int(round(v.ChurrosDuplicator.upgrade_cost))
        score_label.config(text=f"Score: {v.User.score}") # Update the v.User.score_label with the new score
        churrosduplicator_label.config(text=f"Churros Duplicator: {v.ChurrosDuplicator.level} (Cost: {v.ChurrosDuplicator.upgrade_cost} churros)") # Update the v.auto_clicker_label with the new auto clicker level and cost

def buy_chef():
    #autoclicker_increment("Chef")
    from build import score_label, chef_label
    if v.User.score >= v.Chef.upgrade_cost:
        v.User.score -= v.Chef.upgrade_cost
        v.Chef.level += 1
        v.Chef.upgrade_cost *= 1.5
        v.Chef.upgrade_cost = int(round(v.Chef.upgrade_cost))
        score_label.config(text=f"Score: {v.User.score}")
        chef_label.config(text=f"Chef: {v.Chef.level} (Cost: {v.Chef.upgrade_cost} churros)")
    
# Define the buy_cinammonsugar function
def buy_cinammonsugar():
    #global score, click_level, click_upgrade_cost # Access the global score, click_modifier, and click_upgrade_cost variables
    from build import score_label, cinammonsugar_label
    if v.User.score >= v.CinammonSugar.upgrade_cost: # Check if the player has enough score to buy click modifier 1
        v.User.score -= v.CinammonSugar.upgrade_cost # Subtract the cost of click modifier 1 from the score
        v.CinammonSugar.level += 1 # Increase the click modifier by 1
        v.CinammonSugar.upgrade_cost *= 1.5 # Double the cost of click modifier 1
        v.CinammonSugar.upgrade_cost = int(round(v.CinammonSugar.upgrade_cost, 0))
        score_label.config(text=f"Score: {v.User.score}") # Update the v.User.score_label with the new score
        cinammonsugar_label.config(text=f"Cinammon Sugar: {v.CinammonSugar.level} (Cost: {v.CinammonSugar.upgrade_cost} churros)") # Update the cinammonsugar_label with the new click modifier and cost

def buy_chocdip():
    from build import score_label, chocdip_label
    if v.User.score > v.ChocDip.upgrade_cost:
        v.User.score -= v.ChocDip.upgrade_cost
        v.ChocDip.level += 1
        v.ChocDip.upgrade_cost *= 1.5
        v.ChocDip.upgrade_cost = int(round(v.ChocDip.upgrade_cost, 0))
        score_label.config(text=f"Score: {v.User.score}")
        chocdip_label.config(text=f"Chocolate Dip: {v.ChocDip.level} (Cost: {v.ChocDip.upgrade_cost})")

import build as b