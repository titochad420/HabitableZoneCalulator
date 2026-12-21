# Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually
# Requires ttkbootstrap:  pip install ttkbootstrap
import tkinter as tk
import ttkbootstrap as ttkb
import Config_Var as Config
import Func_SType as FuncS
import Func_Ptype as FuncP
import Func_soltype as FuncSol


class Application:
    def __init__(self, root):
        self.root = root
        root.title("Habslop machine")
        root.geometry("720x380")
        root.columnconfigure(0, weight=1, uniform="fields")
        root.columnconfigure(1, weight=1, uniform="fields")
        root.rowconfigure(6, weight=1)

        self.Binary_Check_var = tk.IntVar()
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
            Config.Lm2 = float(self.Luminosity_2_entry.get()) if self.Binary_Check_var.get() else self.Luminosity_2_entry.get()
            if self.Binary_Check_var.get() and self.optionmenu1_var.get().startswith("P"):
                FuncP.Func_PtypeAprox()
                print(Config.Combined_Luminosity)
            elif self.Binary_Check_var.get() and self.optionmenu1_var.get().startswith("S"):
                Config.seperation = float(self.Sep_entry.get())
                FuncS.Func_STypeHabSeperate()
                FuncS.Func_STypeHabClosestapproachSep()
                print(Config.seperation)
            else:
                FuncSol.Func_soltype()
                print(Config.Lm1)
                pass
        except Exception as e:
            print(e)

    def on_change(self):
        self.optionmenu1.config(state="normal" if self.Binary_Check_var.get() else "disabled")
        self.Luminosity_2_entry.config(state="normal" if self.Binary_Check_var.get() else "disabled")
        self.Sep_entry.config(state="normal" if self.Binary_Check_var.get() else "disabled")
        pass


if __name__ == "__main__":
    root = ttkb.Window(themename="litera")
    app = Application(root)
    root.mainloop()
