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

###################################
# Set up the shop window
###################################
shop_window = tk.Toplevel(window) # Create a new Toplevel window that will be a child of the main window
shop_window.title("Upgrades") # Set the title of the shop window
shop_window.geometry("500x400") # Set the dimensions of the shop window

###################################
# Add churros and score to main window
###################################
# Set up the score label

score_label = tk.Label(window, text=f"Score: {v.User.score}") # Create a new Label object that will display the score
score_label.grid(row = 1, column = 1    )
#score_label.pack() # Pack the score_label object into the window, which means that it will be displayed

# Set up images
churros_img = f.add_img("churros") #tk.PhotoImage(file=r"assets\churros.png").subsample(2) # Create a PhotoImage object using the churros.png file, and subsample it by a factor of 2
chocdip_img = f.add_img("dip") #tk.PhotoImage(file=r"assets\dip.png").subsample(2)
chef_img = f.add_img("chef") #tk.PhotoImage(file=r"assets\chef.png").subsample(2) #f.add_img("chef") #tk.PhotoImage(file=r"assets\chef.png").subsample(2)
diamond_churros_img = f.add_img("diamond_churros")
churros_and_dip_img = f.add_img("churros_and_dip")

# Set up the churros button
churros_button = Button(window, image=churros_img, command=f.churros_click, height=500, width = 500) # Create a new button with the churros_img as the image, and set its command to the churros_click function
churros_button.grid(row = 2, column = 1)
#churros_button.pack() # Pack the churros_button into the window, which means that it will be displayed

###################################
# Add details to shop window
###################################

###################################
# Click Modifier
###################################
# Set up the click modifier labels
modifier_label = tk.Label(shop_window, text=f"Click Modifier: {v.User_Click.level} (Cost: {v.User_Click.upgrade_cost} churros)") # Create a new label that will display the click modifier and its cost

modifier_label.pack() # Pack the modifier_label into the shop_window, which means that it will be displayed

# Set up the buy click modifier 1 button
buy_modifier_1_button = tk.Button(shop_window, text="Buy Click Modifier 1", command=f.buy_click_modifier_1)
buy_modifier_1_button.pack(side=RIGHT)

###################################
# Auto Clicker
###################################
# Set up the auto clicker labels
auto_clicker_label = tk.Label(shop_window, text=f"Auto Clicker: {v.Autoclicker.level} (Cost: {v.Autoclicker.upgrade_cost} churros)") # Create a new label that will display the auto clicker level and its cost
auto_clicker_label.pack() # Pack the Autoclicker.label into the shop_window, which means that it will be displayed
# Set up the buy auto clicker button
buy_auto_clicker_button = tk.Button(shop_window, text="Buy Auto Clicker", command=f.buy_auto_clicker)
buy_auto_clicker_button.pack()

chef_label = tk.Label(shop_window, text = f"Chef: {v.Chef.level} (Cost: {v.Chef.upgrade_cost} churros)")
chef_label.pack()

buy_chef_button = tk.Button(shop_window, text = "Buy Chef", command=f.buy_chef)
buy_chef_button.pack()

###################################
# Get everything to run
###################################

# Call the Autoclicker.increment function for the first time after a 1000ms delay
window.after(1, f.auto_clicker_increment)
window.after (1, f.chef_increment)

# Start the GUI main loop
window.mainloop()