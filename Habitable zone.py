import math
import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("Habitable zone Calculator")
root.geometry("500x300")
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

InnerBandLib = None # the innermost point in the optimistic habitable zone or a liberal estimate (I wanted to say libtard but i am gonna be nice for once :3 )
InnerBandTory = None # the innermost point of the conservitive habitable zone called tory for conveiniance
Earthesque = None # the point which conditions of the planet should recive a light amount that is similar to earth/kerbin
OuterPoint = None # the outermost point of the habitable zone, note its the same for the lib and tory (or at least thats what the refernce image I am using says)

Luminosity = None
# Fun fact Some cheeky buggers think that me making a ksp mod is somehow on the same level of bad as 

Lumen_entry = tk.Entry(root)
Lumen_entry.grid(row=4, column=0, padx=10, pady=10)

def func_HabitableZone():
    # Calculate the habitable zone based on the star's luminosity in solar units relative to the Sun
    global Luminosity
    try:
        Luminosity = float(Lumen_entry.get())
        #equations for habitable zone
        InnerBandLib = (math.sqrt(Luminosity/1.50))
        InnerBandTory = (math.sqrt(Luminosity/1.10))
        Earthesque = (math.sqrt(Luminosity/1.00))
        OuterPoint = (math.sqrt(Luminosity/0.53))

        result_lib_band_inner.config(text=f"Calculated inner ideal habitable zone limit: {InnerBandLib:.3f}")
        result_tory_band_inner.config(text=f"Calculated inner conservative  habitable zone limit: {InnerBandTory:.3f}")
        result_earthesque.config(text=f"Calculated point for a planet exactly like earth/kerbin: {Earthesque:.3f}")
        result_outer.config(text=f"Calculated outer limit for the habitable zone: {OuterPoint:.3f}")

    except ValueError:
        messagebox.showerror("Error", "Invalid luminosity value")


result_lib_band_inner = tk.Label(root, text="")
result_lib_band_inner.grid(row=5, column=0, padx=10, pady=10)

result_tory_band_inner = tk.Label(root, text="")
result_tory_band_inner.grid(row=6, column=0, padx=10, pady=10)

result_earthesque = tk.Label(root, text="")
result_earthesque.grid(row=7, column=0, padx=10, pady=10)

result_outer = tk.Label(root, text="")
result_outer.grid(row=7, column=0, padx=10, pady=10)

root.mainloop() 