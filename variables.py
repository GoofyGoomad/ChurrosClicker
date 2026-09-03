import random as random
import time
import asyncio

Autoclickers = []
global grid_row_assigner
grid_row_assigner = 2

import tkinter as tk

class User:    
    name = ""
    magic_churros = 1
    real_churros = 0
    churros = 0 # Set the initial value of the churros variable to 08
    total_cps = 0
    
    """
    Achievements
    """
    
    first_click = False
    hundred_clicks = False
    thousand_clicks = False
    
    def update_churros_score():
        from build import churros_label
        
        #User.old_churros = User.churros
        
        #User.churros = round(User.real_churros, 2)
        churros_label.config(text=f"Churros: {User.churros}")

    def update_total_cps():
        from build import window, cps_label
        cps_label.config(text=f"Churros Per Second: {User.total_cps}")
        User.total_cps = 0
        
        window.after(1000, User.update_total_cps)

class ClickUpgrade:
    def __init__(self, name, c_amount, level, upgrade_cost):
        self.name = name
        self.c_amount = c_amount
        self.level = level
        self.upgrade_cost = upgrade_cost
        self.yields = (self.level * self.c_amount)
    def buy_myself(self):
        from build import churros_label
        if User.churros >= self.upgrade_cost: # Check if the player has enough churros to buy an auto clicker
            User.churros -= self.upgrade_cost # Subtract the cost of the auto clicker from the churros
            self.level += 1 # Increase the auto clicker level by 1
            self.upgrade_cost *= 1.2 # Double the cost of the auto clicker
            self.upgrade_cost = int(round(self.upgrade_cost))
            self.yields = (self.level * self.c_amount)
            churros_label.config(text=f"Churros: {User.churros}") # Update the User.churros_label with the new churros
            self.label.config(text=f"{self.name} (Cost: {self.upgrade_cost} churros)")
            self.button.config(text=f"{self.level} - Buy {self.name}") # Update the auto_clicker_label with the new auto clicker level and cost
    def make_label(self):
        global grid_row_assigner
        from build import window
        self.label = tk.Label(window, anchor = "w", text=f"{self.name} (Cost: {self.upgrade_cost} churros)", width=41, height=2, bg = "brown4", fg = "gold", font = ("Helvetica", 8, "bold"))
        self.label.grid(row = grid_row_assigner, column = 5)
        grid_row_assigner += 1
    def make_button(self):
        global grid_row_assigner
        from build import window
        self.button = tk.Button(window, text=f"{self.level} - Buy {self.name}", command=self.buy_myself, anchor = "w", width=41, height=2, bg = "saddlebrown", activebackground = "saddlebrown", activeforeground = "gold", fg = "gold", font = ("Helvetica", 8, "bold"))
        self.button.grid(row = grid_row_assigner, column = 5)
        self.button.configure(width=40, height=2)
        grid_row_assigner += 1
    def update_text(self):
        self.label.configure(text=f"{self.name} (Cost: {self.upgrade_cost} churros)")
        self.button.configure(text=f"{self.level} - Buy {self.name}")
    def reset(self):
        self.level = 0
        print(self.level)
        print(self.c_amount)
        self.yields = (self.level * self.c_amount)
        self.button.config(text=f"{self.level} - Buy {self.name}")
    def write_to_file(self, f):
        f.write("\n" + str(self.name))
        f.write("\n" + str(self.level))
        f.write("\n" + str(self.upgrade_cost))
    def grab_from_file(self, f):
        click_upgrade_name =  f.readline()
        self.level = int(f.readline())
        self.upgrade_cost = int(f.readline())
        
        self.update_text()

class AnAutoclicker:
    
    def __init__(self, name, level, upgrade_cost, cps):
        
        self.name = name
        self.level = level
        self.upgrade_cost = upgrade_cost
        self.cps = cps
        
        print(self.cps)

        Autoclickers.append(self.name)
    
    def make_label(self):
        global grid_row_assigner
        from build import window
        self.label = tk.Label(window, anchor ="w", text=f"{self.name} (Cost: {self.upgrade_cost})", width=41, height=2, bg = "brown4", fg = "gold", activebackground = "saddlebrown", activeforeground = "gold", font = ("Helvetica", 8, "bold"))
        self.label.grid(row = grid_row_assigner, column = 5)
        grid_row_assigner += 1
    
    def blahautoclicker_increment(self):
        from build import churros_label, window
        
        if self.level > 0:
            if (self.level * self.cps) > 1000:
                wait_time = 1
                User.churros += (int(round((self.level * self.cps) / 1000)) * User.magic_churros)
                User.total_cps += (int(round((self.level * self.cps) / 1000)) * User.magic_churros)
            else:
                wait_time = int(1000 / (self.level * self.cps))
                User.churros += (1 * User.magic_churros)
                User.total_cps += (1 * User.magic_churros)
        else:
            wait_time = 1000
        churros_label.config(text=f"Churros: {User.churros}")
        window.after(wait_time, self.blahautoclicker_increment)
    
    def buy_myself(self):
        from build import churros_label#, churrosduplicator_label
        if User.churros >= self.upgrade_cost: # Check if the player has enough churros to buy an auto clicker
            User.churros -= self.upgrade_cost # Subtract the cost of the auto clicker from the churros
            self.level += 1 # Increase the auto clicker level by 1
            self.upgrade_cost *= 1.2 # Double the cost of the auto clicker
            self.upgrade_cost = int(round(self.upgrade_cost))
            churros_label.config(text=f"Churros: {User.churros}") # Update the User.churros_label with the new churros
            self.label.config(anchor="w", text=f"{self.name} (Cost: {self.upgrade_cost})") # Update the auto_clicker_label with the new auto clicker level and cost
            self.button.config(text=f"{self.level} - Buy {self.name}")
    def make_button(self):
        global grid_row_assigner
        from build import window
        self.button = tk.Button(window, text=f"{self.level} - Buy {self.name}", command=self.buy_myself, anchor = "w", width=41, height=2, bg = "saddlebrown", fg = "gold", font = ("Helvetica", 8, "bold"))
        self.button.grid(row = grid_row_assigner, column = 5)
        self.button.configure(width=40, height=2)
        grid_row_assigner += 1
    def update_text(self):
        self.label.configure(text=f"{self.name} (Cost: {self.upgrade_cost} churros)")
        self.button.configure(text=f"{self.level} - Buy {self.name}")
    def reset(self):
        self.level = 0
        self.button.config(text=f"{self.level} - Buy {self.name}")
    def write_to_file(self, f):
        f.write("\n" + str(self.name))
        f.write("\n" + str(self.level))
        f.write("\n" + str(self.upgrade_cost))
    def grab_from_file(self, f):
        autoclicker_upgrade_name =  f.readline()
        self.level = int(f.readline())
        self.upgrade_cost = int(f.readline())
        
        self.update_text()

class Stock:
    def __init__(self, name, buy_price, sell_price, dividend, volatility):
        self.name = name
        self.amount = 0
        self.buy_price = buy_price
        self.sell_price = sell_price
        self.dividend = dividend
        self.volatility = volatility
    def place_in_market(self, popup, row, place):
        
        self.name_label = tk.Label(popup, text=self.name)
        self.name_label.grid(row = row, column = place, columnspan = 2)
        
        self.stock_amount = tk.Label(popup, text = f"Amount Bought: {self.amount}")
        self.stock_amount.grid(row = (row + 1), column = place, columnspan = 2)
        
        self.buy_price_label = tk.Label(popup, text=f"Buy Price:{self.buy_price}")
        self.buy_price_label.grid(row = (row + 2), column = place)
        self.buy_stock_button = tk.Button(popup, text="Buy Stock", command=self.buy)
        self.buy_stock_button.grid(row = (row + 3), column = place)
        
        self.sell_price_label = tk.Label(popup, text=f"Sell Price:{self.sell_price}")
        self.sell_price_label.grid(row = (row + 2), column = (place + 1))
        self.sell_stock_button = tk.Button(popup, text="Sell Stock", command=self.sell)
        self.sell_stock_button.grid(row = (row + 3), column = (place + 1))
    
    def buy(self):
        from build import churros_label
        
        if User.churros >= self.buy_price:
            User.churros -= self.buy_price
            self.amount += 1
            self.stock_amount.configure(text = f"Amount Bought: {self.amount}")
            churros_label.config(text=f"Churros: {User.churros}")
    
    def sell(self):
        from build import churros_label
        
        if self.amount > 0:
            User.churros += self.sell_price
            self.amount -= 1
            self.stock_amount.configure(text = f"Amount Bought: {self.amount}")
            churros_label.config(text=f"Churros: {User.churros}")
    
    def price_change(self):
        from build import window, churros_label
        
        #self.buy_price_label = tk.Label(window, text=f"Buy Price:{self.buy_price}")
        #self.sell_price_label = tk.Label(window, text=f"Sell Price:{self.sell_price}")
        selection = [1, -1,]
        change = (int(round(random.random() * self.volatility)) * random.choice(selection))
        self.buy_price -= change
        self.sell_price -= change
        if self.buy_price <= 0 or self.sell_price <= 0:
            while self.buy_price <= 0 or self.sell_price <= 0:
                selection = [1, -1,]
                change = (int(round((random.random() * self.volatility)) * random.choice(selection)))
                self.buy_price -= change
                self.sell_price -= change
        payout = self.dividend * (self.sell_price / 100)
        self.buy_price_label.configure(text=f"Buy Price:{self.buy_price}")
        self.sell_price_label.configure(text=f"Sell Price:{self.sell_price}")
        
        User.churros += round((payout * self.amount), 2)
        User.churros = round(User.churros, 2)
        churros_label.config(text=f"Churros: {User.churros}")
        
        window.after(5000, self.price_change)
    def update_text(self):
        self.stock_amount.configure(text = f"Amount Bought: {self.amount}")
        self.buy_price_label.configure(text=f"Buy Price:{self.buy_price}")
        self.sell_price_label.configure(text=f"Sell Price:{self.sell_price}")
        churros_label.config(text=f"Churros: {User.churros}")
    def write_to_file(self, f):
        f.write("\n" + str(self.name))
        f.write("\n" + str(self.amount))
        f.write("\n" + str(self.buy_price))
        f.write("\n" + str(self.sell_price))
    def grab_from_file(self, f):
        stock_name =  f.readline()
        self.amount = int(f.readline())
        self.buy_price = float(f.readline())
        self.sell_price = float(f.readline())
        
        #self.update_text()

#Click upgrades - Increase amount of churros earned per user click
CinammonSugar = ClickUpgrade("Cinammon Sugar", 1, 0, 10)
ChocDip = ClickUpgrade("Chocolate Dip", 2, 0, 40)

#Auto clickers - Automatically clicks each second
ChurrosDuplicator = AnAutoclicker("Churros Duplicator", 0, 10, 1)
Chef = AnAutoclicker("Chef", 0, 100, 5)
AutoFryer = AnAutoclicker("Auto Fryer", 0, 1000, 20)
ChurrosTree = AnAutoclicker("Churros Tree", 0, 10000, 200)
ChurrosBank = AnAutoclicker("Churros Bank", 0, 50000, 500)
PlanetChurros = AnAutoclicker("Planet of Churros", 0, 100000, 1000)
ChurrosQuantamSynthesiser = AnAutoclicker("Quantam Churros Synthesiser", 0, 500000, 5000)
ChurrosTerminal = AnAutoclicker("Churros Terminal", 0, 2000000, 10000)

WhiteChocDip = Stock("White Chocolate Dip", 20, 15, 0.1, 30)
SlicedBananas = Stock("Sliced Bananas", 10, 5, 0.01, 70)
Strawberries = Stock("Strawberries", 50, 40, 0.2, 10)
ChocolateFilledChurros = Stock("Chocolate Filled Churros", 500, 450, 1, 100)

print(ChurrosDuplicator)