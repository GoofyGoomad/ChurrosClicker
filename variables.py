Autoclickers = []

class User:    
    score = 0 # Set the initial value of the score variable to 0
    blessings = 0
    
    """
    Achievements
    """
    
    first_click = 0
    ten_clicks = 0
    twenty_clicks = 0

class AnAutoclicker:
    def __init__(self, name, level, upgrade_cost, cps):
        self.name = name
        self.level = level
        self.upgrade_cost = upgrade_cost
        self.cps = cps
        Autoclickers.append(name)
    
    def blahautoclicker_increment(self):
        from build import score_label, window
        if self.level > 0:
            User.score += 1
        score_label.config(text=f"Score: {User.score}")
        if self.level > 0:
            wait_time = int(1000 / (self.level * self.cps))
        else:
            wait_time = 1000
        window.after(wait_time, self.blahautoclicker_increment)

class CinammonSugar:
    c_amount = 1
    #click modifier - each click is worth more churross
    level = 1 # Set the initial value of the click_modifier variable to 1
    upgrade_cost = 10 #Set the initial value of the User_Click.click_upgrade_cost variable to 10
    game_type = "click_upgrade"

class ChocDip:
    c_amount = 2
    level = 0
    upgrade_cost = 40
    game_Type = "click_upgrade"

#Basic auto clicker - automatically clicks each second
ChurrosDuplicator = AnAutoclicker("ChurrosDuplicator", 0, 10, 1)
Chef = AnAutoclicker("chef", 0, 50, 5)