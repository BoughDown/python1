"""
Final Project GUI - Tommy Bough

Create a GUI for the user to find weather for an entered latitude and longitude for.
"""

# Imports tkinter into VS code as well as API class.
import tkinter as tk
from class_gui import APIInterface

# Sets GUI as the tkinter as well as labeling and size of GUI.
gui = tk.Tk()
gui.title("Weather Finder")
gui.geometry("1200x800")

# Imports background image for the GUI.
background_image = tk.PhotoImage(file = "python1/final_project/backgroundimage2.gif")
background_label = tk.Label(gui, image = background_image)
background_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)

interface = APIInterface(gui)

# Allows GUI to function
gui.mainloop()