# Designed with https://visualtkinter.com - paste this file into File > Import there to edit it visually
import tkinter as tk
from tkinter import ttk


class Application:
    def __init__(self, root):
        self.root = root
        root.title("Habslop machine")
        root.geometry("520x380")
        root.update_idletasks()
        root.geometry(
            f"+{(root.winfo_screenwidth() - 520) // 2}"
            f"+{(root.winfo_screenheight() - 380) // 2}"
        )

        self.Binary_Check_var = tk.IntVar()
        self.optionmenu1_var = tk.StringVar()
        self.optionmenu1_var.set("S-type (orbits around one star or the other)")

        self.Crunch = tk.Button(root, text="Crunch", command=self.Func_Crunch)
        self.Crunch.grid(row=8, column=8, columnspan=2, sticky="w", padx=4, pady=4)

        self.Luminosity_1_entry = tk.Entry(root)
        self.Luminosity_1_entry.grid(row=1, column=0, rowspan=2, sticky="ew", padx=4, pady=4)

        self.w_L1 = tk.Label(root, text="Lumenosity of the first star", wraplength=160)
        self.w_L1.grid(row=0, column=0, columnspan=2, sticky="w", padx=4, pady=4)

        self.Binary_Check = tk.Checkbutton(root, text="Is this star system binary", variable=self.Binary_Check_var, command=self.on_change)
        self.Binary_Check.grid(row=6, column=0, columnspan=3, sticky="w", padx=4, pady=4)

        self.optionmenu1 = tk.OptionMenu(root, self.optionmenu1_var, "S-type (orbits around one star or the other)", "P-Type (orbits around the barycenter)", )
        self.optionmenu1.grid(row=7, column=0, columnspan=6, sticky="w", padx=4, pady=4)
        self.optionmenu1.config(state="disabled")

        self.w_L2 = tk.Label(root, text="Lumenosity of the second star (required for binary systems)", wraplength=190)
        self.w_L2.grid(row=4, column=0, columnspan=4, sticky="w", padx=4, pady=4)

        self.Luminosity_2_entry = tk.Entry(root, state="disabled")
        self.Luminosity_2_entry.grid(row=5, column=0, sticky="ew", padx=4, pady=4)

        self.Sep_lab = tk.Label(root, text="Seperation of stars (for s-type)", wraplength=120)
        self.Sep_lab.grid(row=0, column=7, columnspan=2, sticky="w", padx=4, pady=4)

        self.Sep_entry = tk.Entry(root, state="disabled")
        self.Sep_entry.grid(row=2, column=6, rowspan=2, columnspan=4, sticky="ew", padx=4, pady=4)

        self.w_credit = tk.Label(root, text="Made by Fragmaster_Tito under cc-by-nc-sa", wraplength=270)
        self.w_credit.grid(row=8, column=0, columnspan=5, sticky="w", padx=4, pady=4)

        root.columnconfigure(0, minsize=158, weight=1)
        root.columnconfigure(1, minsize=18)
        root.columnconfigure(2, minsize=18)
        root.columnconfigure(3, minsize=28)
        root.columnconfigure(4, minsize=88)
        root.columnconfigure(5, minsize=18)
        root.columnconfigure(6, minsize=23, weight=1)
        root.columnconfigure(7, minsize=53, weight=1)
        root.columnconfigure(8, minsize=83, weight=1)
        root.columnconfigure(9, minsize=23, weight=1)
        root.rowconfigure(0, minsize=38)
        root.rowconfigure(1, minsize=22)
        root.rowconfigure(2, minsize=22)
        root.rowconfigure(3, minsize=22)
        root.rowconfigure(4, minsize=46)
        root.rowconfigure(5, minsize=36)
        root.rowconfigure(6, minsize=38)
        root.rowconfigure(7, minsize=38)
        root.rowconfigure(8, minsize=34)

    def Func_Crunch(self):
        pass

    def on_change(self):
        self.optionmenu1.config(state="normal" if self.Binary_Check_var.get() else "disabled")
        self.Luminosity_2_entry.config(state="normal" if self.Binary_Check_var.get() else "disabled")
        self.Sep_entry.config(state="normal" if self.Binary_Check_var.get() else "disabled")
        pass


if __name__ == "__main__":
    root = tk.Tk()
    app = Application(root)
    root.mainloop()
