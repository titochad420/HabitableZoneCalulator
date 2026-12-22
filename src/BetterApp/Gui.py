# Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually
# Requires ttkbootstrap:  pip install ttkbootstrap
import tkinter as tk
import ttkbootstrap as ttkb
import Config_Var as Config
import Func_SType as FuncS
import Func_Ptype as FuncP
import Func_soltype as FuncSol
import math
import Log
from tkinter.messagebox import showerror


class Application:
    def __init__(self, root):
        self.root = root
        root.title("Habslop machine")
        root.geometry("720x380")
        root.columnconfigure(0, weight=1, uniform="fields")
        root.columnconfigure(1, weight=1, uniform="fields")
        root.rowconfigure(6, weight=1)

        self.Binary_Check_var = tk.IntVar()
        self.Save_Check_var = tk.IntVar()
        self.optionmenu1_var = tk.StringVar()
        self.optionmenu1_var.set("S-type (orbits around one star or the other)")

        self.Crunch = ttkb.Button(root, text="Crunch", command=self.Func_Crunch)
        self.Crunch.grid(row=7, column=1, sticky="e", padx=(8, 16), pady=(12, 16))

        self.Luminosity_1_entry = ttkb.Entry(root)
        self.Luminosity_1_entry.grid(row=1, column=0, sticky="ew", padx=(16, 8), pady=(0, 8))

        self.w_L1 = ttkb.Label(root, text="Lumenosity of the first star", wraplength=220)
        self.w_L1.grid(row=0, column=0, sticky="w", padx=(16, 8), pady=(16, 4))

        self.Binary_Check = ttkb.Checkbutton(root, text="Is this star system binary", variable=self.Binary_Check_var, command=self.on_change)
        self.Binary_Check.grid(row=2, column=0, columnspan=2, sticky="w", padx=16, pady=(8, 4))

        self.Save_Check = ttkb.Checkbutton(root, text="Save results", variable=self.Save_Check_var)
        self.Save_Check.grid(row=6, column=0, sticky="w", padx=16, pady=(8, 4))

        self.optionmenu1 = ttkb.OptionMenu(root, self.optionmenu1_var, "S-type (orbits around one star or the other)", "S-type (orbits around one star or the other)", "P-Type (orbits around the barycenter)")
        self.optionmenu1.grid(row=5, column=0, columnspan=2, sticky="ew", padx=16, pady=(8, 4))
        self.optionmenu1.configure(state="disabled")

        self.w_L2 = ttkb.Label(root, text="Lumenosity of the second star (required for binary systems)", wraplength=220)
        self.w_L2.grid(row=0, column=1, sticky="w", padx=(8, 16), pady=(16, 4))

        self.Luminosity_2_entry = ttkb.Entry(root, state="disabled")
        self.Luminosity_2_entry.grid(row=1, column=1, sticky="ew", padx=(8, 16), pady=(0, 8))

        self.Sep_lab = ttkb.Label(root, text="Seperation of stars (for s-type)", wraplength=460)
        self.Sep_lab.grid(row=3, column=0, columnspan=2, sticky="w", padx=16, pady=(8, 4))

        self.Sep_entry = ttkb.Entry(root, state="disabled")
        self.Sep_entry.grid(row=4, column=0, columnspan=2, sticky="ew", padx=16, pady=(0, 4))

        self.w_credit = ttkb.Label(root, text="Made by Fragmaster_Tito under cc-by-nc-sa")
        self.w_credit.grid(row=7, column=0, sticky="w", padx=(16, 8), pady=(12, 16))

    def Func_Crunch(self):
        try:
            Config.Lm1 = float(self.Luminosity_1_entry.get())
            if not math.isfinite(Config.Lm1) or Config.Lm1 < 0:
                raise ValueError("First star luminosity must be a non-negative finite number.")

            is_binary = self.Binary_Check_var.get()
            Config.Lm2 = float(self.Luminosity_2_entry.get()) if is_binary else None
            if is_binary and (not math.isfinite(Config.Lm2) or Config.Lm2 < 0):
                raise ValueError("Second star luminosity must be a non-negative finite number.")

            if is_binary and self.optionmenu1_var.get().startswith("P"):
                system_type = "P"
                FuncP.Func_PtypeAprox()
                print(Config.Combined_Luminosity)
            elif is_binary and self.optionmenu1_var.get().startswith("S"):
                system_type = "S"
                Config.seperation = float(self.Sep_entry.get())
                if not math.isfinite(Config.seperation) or Config.seperation < 0:
                    raise ValueError("Separation must be a non-negative finite number.")
                FuncS.Func_STypeHabSeperate()
                FuncS.Func_STypeHabClosestapproachSep()
                print(Config.seperation)
            else:
                system_type = "single"
                FuncSol.Func_soltype()
                print(Config.Lm1)
        except ValueError as e:
            showerror("Invalid input", str(e), parent=self.root)
            return
        if self.Save_Check_var.get():
            try:
                Log.save_results(system_type)
            except OSError as e:
                showerror("Could not save results", str(e), parent=self.root)

        self.Func_Results_Display()

    def on_change(self):
        self.optionmenu1.config(state="normal" if self.Binary_Check_var.get() else "disabled")
        self.Luminosity_2_entry.config(state="normal" if self.Binary_Check_var.get() else "disabled")
        self.Sep_entry.config(state="normal" if self.Binary_Check_var.get() else "disabled")
        pass


    def Func_Results_Display(self):
        win = tk.Toplevel(self.root)
        win.title("Results")

        results = [("Luminosity 1", Config.Lm1)]
        if self.Binary_Check_var.get():
            results.append(("Luminosity 2", Config.Lm2))

        if self.Binary_Check_var.get() and self.optionmenu1_var.get().startswith("S"):
            results.extend([
                ("Star 1 inner optimistic", Config.STypea_InnerBandLib),
                ("Star 1 inner conservative", Config.STypea_InnerBandTory),
                ("Star 1 Earthesque", Config.STypea_Earthesque),
                ("Star 1 outer", Config.STypea_OuterPoint),
                ("Star 2 inner optimistic", Config.STypeb_InnerBandLib),
                ("Star 2 inner conservative", Config.STypeb_InnerBandTory),
                ("Star 2 Earthesque", Config.STypeb_Earthesque),
                ("Star 2 outer", Config.STypeb_OuterPoint),
                ("Overlap", Config.Overlap),
            ])
        else:
            if self.Binary_Check_var.get():
                results.append(("Combined", Config.Combined_Luminosity))
            results.extend([
                ("Inner optimistic", Config.InnerBandLib),
                ("Inner conservative", Config.InnerBandTory),
                ("Earthesque", Config.Earthesque),
                ("Outer", Config.OuterPoint),
            ])

        tk.Label(win, text="Results here:").grid(row=0, column=0)
        for row, (label, value) in enumerate(results, start=1):
            tk.Label(win, text=f"{label}: {value}").grid(row=row, column=0)




if __name__ == "__main__":
    root = ttkb.Window(themename="litera")
    app = Application(root)
    root.mainloop()
