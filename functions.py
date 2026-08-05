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

def autoclicker_increment(autoclicker):
    from build import score_label, window
    from variables import autoclicker
    v.User.score += (autoclicker.level * autoclicker.cps)
    autoclicker.level += 1
    autoclicker.upgrade_cost *= 1.5
    autoclicker.upgrade_cost = int(round(autoclicker.upgrade_cost))
    score_label.config(text=f"Score: {v.User.score}")
    window.after(1000, autoclicker_increment)
    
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
    v.User.score += (v.User_Click.level * v.User_Click.c_amount)
    score_label.config(text=f"Score: {v.User.score}")
    
    if v.User.score >= 10 and v.User.score < 20:
        change_img(churros_and_dip_img)
        if v.User.ten_clicks == 0:
            #v.User.ten_clicks = True
            popupmsg("Take this dip to help you on your churros journey", "You now have 10 cookies!")
            v.User.ten_clicks = 1
    elif v.User.score >= 20:
        change_img(diamond_churros_img)
        if v.User.twenty_clicks == 0:
            popupmsg("Churros are better than diamonds, but diamond churros are better than both.", "You now have 20 cookies!")
            v.User.twenty_clicks = 1

def chef_increment():
    from build import score_label, window
    v.User.score += (v.Chef.level * v.Chef.cps)
    score_label.config(text=f"Score: {v.User.score}")
    wait_time = int(1000 / (v.Chef.level * v.Chef.cps))
    if v.Chef.level > 0:
        window.after(wait_time, chef_increment)
    
def auto_clicker_increment():
    from build import score_label, window
    v.User.score += (v.Autoclicker.level * v.Autoclicker.cps) 
    # Update the score label with the new score
    score_label.config(text=f"Score: {v.User.score}")
        # Schedule the function to be called again in 1000 milliseconds (1 second)
    window.after(1000, auto_clicker_increment)

# Define the buy_auto_clicker_ function
def buy_auto_clicker():
    #global score, Autoclicker.level, Autoclicker.upgrade_cost # Access the global score, v.Autoclicker.level, and v.Autoclicker.upgrade_cost variables
    from build import score_label, auto_clicker_label
    if v.User.score >= v.Autoclicker.upgrade_cost: # Check if the player has enough score to buy an auto clicker
        v.User.score -= v.Autoclicker.upgrade_cost # Subtract the cost of the auto clicker from the score
        v.Autoclicker.level += 1 # Increase the auto clicker level by 1
        v.Autoclicker.upgrade_cost *= 1.5 # Double the cost of the auto clicker
        v.Autoclicker.upgrade_cost = int(round(v.Autoclicker.upgrade_cost))
        score_label.config(text=f"Score: {v.User.score}") # Update the v.User.score_label with the new score
        auto_clicker_label.config(text=f"Auto Clicker: {v.Autoclicker.level} (Cost: {v.Autoclicker.upgrade_cost} churros)") # Update the v.auto_clicker_label with the new auto clicker level and cost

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
    
# Define the buy_click_modifier_1 function
def buy_click_modifier_1():
    #global score, click_level, click_upgrade_cost # Access the global score, click_modifier, and click_upgrade_cost variables
    from build import score_label, click_modifier_label
    if v.User.score >= click_upgrade_cost: # Check if the player has enough score to buy click modifier 1
        v.User.score -= click_upgrade_cost # Subtract the cost of click modifier 1 from the score
        v.User_Click.level += 1 # Increase the click modifier by 1
        v.User_Click.upgrade_cost *= 1.5 # Double the cost of click modifier 1
        v.User_Click.upgrade_cost = int(round(v.User_Click.upgrade_cost, 0))
        score_label.config(text=f"Score: {v.User.score}") # Update the v.User.score_label with the new score
        click_modifier_label.config(text=f"Click Modifier: {v.User_Click.level} (Cost: {upgrade_cost} churross)") # Update the click_modifier_label with the new click modifier and cost

import build as b