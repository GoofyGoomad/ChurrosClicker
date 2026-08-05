class User:    
    score = 0 # Set the initial value of the score variable to 0
    blessings = 0
    
    """
    Achievements
    """
    ten_clicks = 0
    twenty_clicks = 0

class User_Click:
    c_amount = 1
    #click modifier - each click is worth more churross
    level = 1 # Set the initial value of the click_modifier variable to 1
    upgrade_cost = 10 #Set the initial value of the User_Click.click_upgrade_cost variable to 10
    game_type = "click_upgrade"

#Basic auto clicker - automatically clicks each second
class Autoclicker:    
    level = 0 # Set the initial value of the auto_clicker_level variable to 0
    upgrade_cost = 10 # Set the initial value of the auto_clicker_cost variable to 10
    cps = 1 #set a points value for each auto click
    game_type = "autoclicker"

class Chef:
    level = 0
    upgrade_cost =  50
    cps = 5
    game_type = "autoclicker"