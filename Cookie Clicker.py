# Import the tkinter module and rename it as "tk"
import tkinter as tk
###################################
#setup all the initial variables and values
###################################
score = 0 # Set the initial value of the score variable to 0

#click modifier - each click is worth more churross
click_modifier_level = 1 # Set the initial value of the click_modifier variable to 1
click_modifier_cost = 10 #Set the initial value of the click_modifier_cost variable to 10
click_modifier_value = 1

#Basic auto clicker - automatically clicks each second
auto_clicker_level = 0 # Set the initial value of the auto_clicker_level variable to 0
auto_clicker_cost = 10 # Set the initial value of the auto_clicker_cost variable to 10
auto_clicker_value = 1 #set a points value for each auto click

###################################
#Define all the functions
###################################
# Define the churros_click function - What happens when I click the churros
def churros_click():
    global score # Access the global score variable
    score += (click_modifier_level * click_modifier_value) # Add the click_modifier to the score. you can add more here
    score_label.config(text=f"Score: {score}") # Update the score_label with the new score

# Set up the auto clicker increment function - This runs every second (1000ms)
def auto_clicker_increment():
    # Access the global score
    global score  
    # Increase the score by the level of the auto clicker
    score += (auto_clicker_level * auto_clicker_value) 
    # Update the score label with the new score
    score_label.config(text=f"Score: {score}")
        # Schedule the function to be called again in 1000 milliseconds (1 second)
    window.after(1000, auto_clicker_increment)

# Define the buy_auto_clicker function
def buy_auto_clicker():
    global score, auto_clicker_level, auto_clicker_cost # Access the global score, auto_clicker_level, and auto_clicker_cost variables
    if score >= auto_clicker_cost: # Check if the player has enough score to buy an auto clicker
        score -= auto_clicker_cost # Subtract the cost of the auto clicker from the score
        auto_clicker_level += 1 # Increase the auto clicker level by 1
        auto_clicker_cost *= 2 # Double the cost of the auto clicker
        score_label.config(text=f"Score: {score}") # Update the score_label with the new score
        auto_clicker_label.config(text=f"Auto Clicker: {auto_clicker_level} (Cost: {auto_clicker_cost} churross)") # Update the auto_clicker_label with the new auto clicker level and cost

# Define the buy_click_modifier_1 function
def buy_click_modifier_1():
    global score, click_modifier_level, click_modifier_cost # Access the global score, click_modifier, and click_modifier_cost variables
    if score >= click_modifier_cost: # Check if the player has enough score to buy click modifier 1
        score -= click_modifier_cost # Subtract the cost of click modifier 1 from the score
        click_modifier_level += 1 # Increase the click modifier by 1
        click_modifier_cost *= 2 # Double the cost of click modifier 1
        score_label.config(text=f"Score: {score}") # Update the score_label with the new score
        click_modifier_label.config(text=f"Click Modifier: {click_modifier_level} (Cost: {click_modifier_cost} churross)") # Update the click_modifier_label with the new click modifier and cost

###################################
# Set up the main window
###################################
window = tk.Tk() # Create a new window object using the Tk() class
window.title("churros Clicker") # Set the title of the window
window.geometry("400x300") # Set the dimensions of the window

###################################
# Set up the shop window
###################################
shop_window = tk.Toplevel(window) # Create a new Toplevel window that will be a child of the main window
shop_window.title("Shop") # Set the title of the shop window
shop_window.geometry("250x200") # Set the dimensions of the shop window

###################################
# Add churros and score to main window
###################################
# Set up the score label

score_label = tk.Label(window, text=f"Score: {score}") # Create a new Label object that will display the score
score_label.pack() # Pack the score_label object into the window, which means that it will be displayed

# Set up the churros image
churros_img = tk.PhotoImage(file="assets\churros.png").subsample(2) # Create a PhotoImage object using the churros.png file, and subsample it by a factor of 2
# Set up the churros button
churros_button = tk.Button(window, image=churros_img, command=churros_click) # Create a new button with the churros_img as the image, and set its command to the churros_click function
churros_button.pack() # Pack the churros_button into the window, which means that it will be displayed

###################################
# Add details to shop window
###################################

###################################
# Click Modifier
###################################
# Set up the click modifier labels
click_modifier_label = tk.Label(shop_window, text=f"Click Modifier: {click_modifier_level} (Cost: {click_modifier_cost} churross)") # Create a new label that will display the click modifier and its cost
click_modifier_label.pack() # Pack the click_modifier_label into the shop_window, which means that it will be displayed

# Set up the buy click modifier 1 button
buy_click_modifier_1_button = tk.Button(shop_window, text="Buy Click Modifier 1", command=buy_click_modifier_1)
buy_click_modifier_1_button.pack()

###################################
# Auto Clicker
###################################
# Set up the auto clicker labels
auto_clicker_label = tk.Label(shop_window, text=f"Auto Clicker: {auto_clicker_level} (Cost: {auto_clicker_cost} churross)") # Create a new label that will display the auto clicker level and its cost
auto_clicker_label.pack() # Pack the auto_clicker_label into the shop_window, which means that it will be displayed
# Set up the buy auto clicker button
buy_auto_clicker_button = tk.Button(shop_window, text="Buy Auto Clicker", command=buy_auto_clicker)
buy_auto_clicker_button.pack()



###################################
# Get everything to run
###################################

# Call the auto_clicker_increment function for the first time after a 1000ms delay
window.after(1000, auto_clicker_increment)

# Start the GUI main loop
window.mainloop()