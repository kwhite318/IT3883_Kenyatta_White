# Program Name: Assignment3.py
# Course: IT3883/Section W01
# Student Name: Kenyatta White
# Assignment Number: 3
# Due Date: 10/10/2026

# Purpose: this program takes the user's input to convert miles per
#gallon to kilometers per liter. The conversion result gets
#updated with each number typed and redirects user to insert accepted
#value types

# resources used to complete the assignment: Module 3-1 and module 3-2 GUI slide,
#geeksforgeeks tutorial: https://www.geeksforgeeks.org/python/python-tkinter-tutorial/
import tkinter as tk
from tkinter import ttk

# conversion factor used to convert miles per gallon to kilometers per liter
CONVERSION = 0.425143707
# sconverting the mpg value into km/l using the conversion factor
def mpg_to_kml(mpg):
    return mpg * CONVERSION

# checking for the input before each keystroke is accepted
#it will allows digits and one decimal point so the user can enter a valid number
def allow_typing(proposed):
    if proposed in ("", "."):
        return True
    if proposed.count(".") > 1:
        return False
    return proposed.replace(".", "", 1).isdigit()

# updating the converted result whenever the user releases a key which allows the answer to change automatically without clicking a button
def update_result(event):
    typed = mpg_box.get()

    #clears the output when the input box is empty
    if typed == "":
        result_label.config(text="")
        return

    # converts the input to a number and displays the result up to four decimal places
    #handles invalid input in case
    try:
        result_label.config(text=f"{mpg_to_kml(float(typed)):.4f}")
    except ValueError:
        result_label.config(text="Enter a number")

# creates the main application window and sets its title
window = tk.Tk()
window.title("MPG to KM/L Converter")

#input row: displays a label, creates a box for entering the mpg value
# padx and pady add horizontal and vertical spacing around the  widgets
ttk.Label(window, text="Miles per gallon:").grid(row=0, column=0, padx=10, pady=10)

#registers the input validation function and passes it the input
valcmd = (window.register(allow_typing), "%P")
mpg_box = ttk.Entry(window, validate="key", validatecommand=valcmd)
mpg_box.grid(row=0, column=1, padx=10, pady=10)

# output row: displays a label for the converted measurement
ttk.Label(window, text="Kilometers per liter:").grid(row=1, column=0, padx=10, pady=10)

# creates an initially empty label where the converted result will appear
result_label = ttk.Label(window, text="", width=20)
result_label.grid(row=1, column=1, padx=10, pady=10)

#links key release events in the input box to the function that updates  the result
mpg_box.bind("<KeyRelease>", update_result)
# keeps the window open and waits for user
window.mainloop()

