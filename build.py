# Import the tkinter module and rename it as "tk"
import tkinter as tk
from tkinter import *
import variables as v
import functions as f
###################################
# Set up the main window
###################################
window = tk.Tk() # Create a new window object using the Tk() class
window.title("Churros Clicker") # Set the title of the window
window.geometry("1200x900") # Set the dimensions of the window
window.configure(bg="salmon")

###################################
# Set up the shop window
###################################
"""
window = tk.Toplevel(window) # Create a new Toplevel window that will be a child of the main window
window.title("Upgrades") # Set the title of the shop window
window.geometry("500x400") # Set the dimensions of the shop window
"""
###################################
# Add churros and score to main window
###################################
# Set up the score label

score_label = tk.Label(window, text=f"Churros: {v.User.score}") # Create a new Label object that will display the score
score_label.grid(row = 1, column = 1)
#score_label.grid() # Pack the score_label object into the window, which means that it will be displayed

# Set up images
churros_img = f.add_img("churros") #tk.PhotoImage(file=r"assets\churros.png").subsample(2) # Create a PhotoImage object using the churros.png file, and subsample it by a factor of 2
chocdip_img = f.add_img("dip") #tk.PhotoImage(file=r"assets\dip.png").subsample(2)
chef_img = f.add_img("chef") #tk.PhotoImage(file=r"assets\chef.png").subsample(2) #f.add_img("chef") #tk.PhotoImage(file=r"assets\chef.png").subsample(2)
diamond_churros_img = f.add_img("diamond_churros")
churros_and_dip_img = f.add_img("churros_and_dip")

# Set up the churros button
churros_button = Button(window, image=churros_img, command=f.churros_click, height=500, width = 500) # Create a new button with the churros_img as the image, and set its command to the churros_click function
churros_button.grid(row = 20, column = 1)
#churros_button.grid() # Pack the churros_button into the window, which means that it will be displayed

###################################
# Add details to shop window
###################################

###################################
# Click Modifier
###################################
# Set up the click modifier labels
cinammonsugar_label = tk.Label(window, text=f"Cinammon Sugar: {v.CinammonSugar.level} (Cost: {v.CinammonSugar.upgrade_cost} churros)") # Create a new label that will display the click modifier and its cost
cinammonsugar_label.grid(row = 1, column = 3) # Pack the modifier_label into the window, which means that it will be displayed

# Set up the buy click modifier 1 button
buy_cinammonsugar = tk.Button(window, text="Buy Cinammon Sugar", command=f.buy_cinammonsugar)
buy_cinammonsugar.grid(row = 2, column = 3)

chocdip_label = tk.Label(window, text=f"Chocolate Dip: {v.ChocDip.level} (Cost: {v.ChocDip.upgrade_cost})")
chocdip_label.grid(row = 3, column = 3)

buy_chocdip = tk.Button(window, text = "Buy Chocolate Dip", command = f.buy_chocdip)
buy_chocdip.grid(row = 4, column = 3)

whitespace = tk.Label(window, text="           ")
whitespace.grid(row=1, column=2)
###################################
# Auto Clicker
###################################
# Set up the auto clicker labels
churrosduplicator_label = tk.Label(window, text=f"Churros Duplicator: {v.ChurrosDuplicator.level} (Cost: {v.ChurrosDuplicator.upgrade_cost} churros)") # Create a new label that will display the auto clicker level and its cost
churrosduplicator_label.grid(row = 5, column = 3) # Pack the ChurrosDuplicator.label into the window, which means that it will be displayed
# Set up the buy auto clicker button
buy_churrosduplicator_button = tk.Button(window, text="Buy Churros Duplicator", command=f.buy_churrosduplicator)
buy_churrosduplicator_button.grid(row = 6, column = 3)

chef_label = tk.Label(window, text = f"Chef: {v.Chef.level} (Cost: {v.Chef.upgrade_cost} churros)")
chef_label.grid(row = 7, column = 3)

buy_chef_button = tk.Button(window, text = "Buy Chef", command=f.buy_chef)
buy_chef_button.grid(row = 8, column = 3)

###################################
# Get everything to run
###################################

# Call the ChurrosDuplicator.increment function for the first time after a 1000ms delay
window.after(1, f.chef_increment)
window.after(1, f.churrosduplicator_increment)

# Start the GUI main loop
window.mainloop()