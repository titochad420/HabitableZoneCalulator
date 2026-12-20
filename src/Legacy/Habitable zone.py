import math
import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("Habitable Zone Calculator")
root.geometry("600x360")
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

InnerBandLib = None # the innermost point in the optimistic habitable zone or a liberal estimate (I wanted to say libtard but i am gonna be nice for once :3 )
InnerBandTory = None # the innermost point of the conservitive habitable zone called tory for conveiniance
Earthesque = None # the point which conditions of the planet should recive a light amount that is similar to earth/kerbin
OuterPoint = None # the outermost point of the habitable zone, note its the same for the lib and tory (or at least thats what the refernce image I am using says)

Luminosity = None
# Fun fact Some cheeky buggers think that me making a ksp mod is somehow on the same level of bad as Hitler for some reason
prompt = tk.Label(root, text="enter the solar luminosity units aka 1 being for the suns lumenosity")
prompt.grid(row=2, column=0, padx=0, pady=0)

Lumen_entry = tk.Entry(root)
Lumen_entry.grid(row=3, column=0, columnspan=2, sticky="ew", padx=12, pady=8)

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

        result_lib_band_inner.config(text=f"Optimistic inner limit: {InnerBandLib:.3f} AU")
        result_tory_band_inner.config(text=f"Conservative inner limit: {InnerBandTory:.3f} AU")
        result_earthesque.config(text=f"Earth-equivalent orbit: {Earthesque:.3f} AU")
        result_outer.config(text=f"Outer limit: {OuterPoint:.3f} AU")

    except ValueError:
        messagebox.showerror("Error", "Invalid luminosity value")

button_frame = tk.Frame(root)
button_frame.grid(row=4, column=0, columnspan=2, padx=12, pady=8)

calculate_button = tk.Button(button_frame, text="Calculate", command=func_HabitableZone)
calculate_button.pack(side="left", padx=(0, 5))

result_lib_band_inner = tk.Label(root, text="")
result_lib_band_inner.grid(row=5, column=0, columnspan=2, sticky="w", padx=12, pady=5)

result_tory_band_inner = tk.Label(root, text="")
result_tory_band_inner.grid(row=6, column=0, columnspan=2, sticky="w", padx=12, pady=5)

result_earthesque = tk.Label(root, text="")
result_earthesque.grid(row=7, column=0, columnspan=2, sticky="w", padx=12, pady=5)

result_outer = tk.Label(root, text="")
result_outer.grid(row=8, column=0, columnspan=2, sticky="w", padx=12, pady=5)

root.mainloop() 