# Import the tkinter module and rename it as "tk"
import tkinter as tk
from tkinter import *
import variables as v
import functions as f
import account as a
import market as m
import asyncio

###################################
# Set up the main window
###################################
window = tk.Tk() # Create a new window object using the Tk() class
window.title("Churros Clicker") # Set the title of the window
window.geometry("1920x1080") # Set the dimensions of the window
window.configure(bg="brown")

window.wm_attributes("-fullscreen")

account_button = Button(window, text="Account", command=a.account_popup)
account_button.grid(row = 1, column = 1)
save_progress_button = Button(window, text="Save progress", command=a.save_progress)
save_progress_button.grid(row = 1, column = 2)

sacrifice_button = Button(window, text="Sacrifice Churros", command=f.sacrifice_popup)
sacrifice_button.grid(row = 4, column = 2)

churros_market_button = Button(window, text="Open Churros Market", command=m.market_popup)
churros_market_button.grid(row = 6, column = 2)

###################################
# Add churros and churros to main window
###################################
# Set up the churros label

churros_label = tk.Label(window, justify="left", text=f"Churros: {v.User.churros}") # Create a new Label object that will display the churros
churros_label.grid(row = 1, column = 3)

cps_label = tk.Label(window, justify="left", text=f"Total Churros Per Second: {v.User.total_cps}")
cps_label.grid(row = 2, column = 3)

# Set up images
churros_img = f.add_img("churros") #tk.PhotoImage(file=r"assets\churros.png").subsample(2) # Create a PhotoImage object using the churros.png file, and subsample it by a factor of 2
chocdip_img = f.add_img("dip") #tk.PhotoImage(file=r"assets\dip.png").subsample(2)
chef_img = f.add_img("chef") #tk.PhotoImage(file=r"assets\chef.png").subsample(2) #f.add_img("chef") #tk.PhotoImage(file=r"assets\chef.png").subsample(2)
diamond_churros_img = f.add_img("diamond_churros")
churros_and_dip_img = f.add_img("churros_and_dip")

churros_button_whitespace = tk.Label(window, text = "                                                                                                                                                                                                                    ")
churros_button_whitespace.grid(row = 4, column = 3)
churros_button_whitespace.configure(bg = "brown")

# Set up the churros button
churros_button = Button(window, image=churros_img, command=f.churros_click, height=500, width = 500, bg = "salmon", activebackground = "salmon") # Create a new button with the churros_img as the image, and set its command to the churros_click function
#churros_button.place(x = 100, y = 300)
churros_button.grid(row = 2, column = 3, sticky="", rowspan="100")

###################################
# Add details to shop window
###################################

###################################
# Click Upgrades
###################################
# Set up the click modifier labels
v.CinammonSugar.make_label()
v.CinammonSugar.make_button()
#cinammonsugar_label = tk.Label(window, text=f"Cinammon Sugar: {v.CinammonSugar.level} (Cost: {v.CinammonSugar.upgrade_cost} churros)") # Create a new label that will display the click modifier and its cost
#cinammonsugar_label.grid(row = 1, column = 3) # Pack the modifier_label into the window, which means that it will be displayed

# Set up the buy click modifier 1 button
"""
buy_cinammonsugar = tk.Button(window, text="Buy Cinammon Sugar", command=f.buy_cinammonsugar)
buy_cinammonsugar.grid(row = 2, column = 3)
"""

v.ChocDip.make_label()
v.ChocDip.make_button()
#chocdip_label = tk.Label(window, text=f"Chocolate Dip: {v.ChocDip.level} (Cost: {v.ChocDip.upgrade_cost})")
#chocdip_label.grid(row = 3, column = 3)

"""
buy_chocdip = tk.Button(window, text = "Buy Chocolate Dip", command = f.buy_chocdip)
buy_chocdip.grid(row = 4, column = 3)
"""

#TODO modularise making of labels and buttons in tkinter
#TODO Add a churros dragon for cammy
#TODO Add golden churros like golden cookies

whitespace = tk.Label(window, text="           ")
whitespace.grid(row=1, column=4)
whitespace.configure(bg="brown")

###################################
# Auto Clicker
###################################
# Set up the auto clicker labels
#churrosduplicator_label = tk.Label(window, text=f"Churros Duplicator: {v.ChurrosDuplicator.level} (Cost: {v.ChurrosDuplicator.upgrade_cost} churros)") # Create a new label that will display the auto clicker level and its cost
#churrosduplicator_label.grid(row = 5, column = 3) # Pack the ChurrosDuplicator.label into the window, which means that it will be displayed

# Set up the buy auto clicker button

"""
buy_churrosduplicator_button = tk.Button(window, text="Buy Churros Duplicator", command=f.buy_churrosduplicator)
buy_churrosduplicator_button.grid(row = 6, column = 3)
"""

v.ChurrosDuplicator.make_label()
v.ChurrosDuplicator.make_button()

v.Chef.make_label()
v.Chef.make_button()

v.AutoFryer.make_label()
v.AutoFryer.make_button()

v.ChurrosTree.make_label()
v.ChurrosTree.make_button()

v.ChurrosBank.make_label()
v.ChurrosBank.make_button()

v.PlanetChurros.make_label()
v.PlanetChurros.make_button()

v.ChurrosQuantamSynthesiser.make_label()
v.ChurrosQuantamSynthesiser.make_button()

v.ChurrosTerminal.make_label()
v.ChurrosTerminal.make_button()

#account_popup = tk.Toplevel(window)
#account_popup.wm_title

###################################
# Get everything to run
###################################

# Call the autoclicker functions after a 1ms delay
window.after(1, v.ChurrosDuplicator.blahautoclicker_increment)
window.after(1, v.Chef.blahautoclicker_increment)
window.after(1, v.AutoFryer.blahautoclicker_increment)
window.after(1, v.ChurrosTree.blahautoclicker_increment)
window.after(1, v.ChurrosBank.blahautoclicker_increment)
window.after(1, v.PlanetChurros.blahautoclicker_increment)
window.after(1, v.ChurrosQuantamSynthesiser.blahautoclicker_increment)
window.after(1, v.ChurrosTerminal.blahautoclicker_increment)

window.after(1000, v.User.update_total_cps)

# Start the GUI main loop
window.mainloop()