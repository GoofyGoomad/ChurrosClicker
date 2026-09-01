import tkinter as tk
import variables as v

def market_popup():
    from build import window
    popup = tk.Toplevel(window)
    popup.wm_title("Churros Market")
    popup.geometry("800x450")
    
    v.WhiteChocDip.place_in_market(popup, 1, 1)
    v.SlicedBananas.place_in_market(popup, 1, 5)
    v.Strawberries.place_in_market(popup, 5, 1)
    v.ChocolateFilledChurros.place_in_market(popup, 5, 5)
    
    close_button = tk.Button(popup, text="Close", command = popup.destroy)
    close_button.grid(row = 20, column = 10)
    
    # Call stock price changes
    window.after(5000, v.WhiteChocDip.price_change)
    window.after(5000, v.SlicedBananas.price_change)
    window.after(5000, v.Strawberries.price_change)
    window.after(5000, v.ChocolateFilledChurros.price_change)