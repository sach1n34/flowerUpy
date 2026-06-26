import tkinter as tk
from time import strftime
import tkinter.font as tkFont

root = tk.Tk()
root.title("Digital Clock")
root.configure(bg="#0a0a0f")
root.resizable(False, False)

# --- Time display ---
time_label = tk.Label(
    root,
    font=('Courier New', 64, 'bold'),
    background='#0a0a0f',
    foreground='#00ff3c',
    padx=40, pady=20
)
time_label.pack()

# --- Date display ---
date_label = tk.Label(
    root,
    font=('Courier New', 16),
    background="#0a0a0f",
    foreground="#711111",
    pady=4
)
date_label.pack()

# --- Day display ---
day_label = tk.Label(
    root,
    font=('Courier New', 12),
    background='#0a0a0f',
    foreground='#009922',
    pady=6
)
day_label.pack()

def update_clock():
    time_str = strftime('%I:%M:%S %p')
    date_str = strftime('%d %b %Y')
    day_str  = strftime('%A').upper()
    
    time_label.config(text=time_str)
    date_label.config(text=date_str)
    day_label.config(text=day_str)
    
    root.after(1000, update_clock)

update_clock()
root.mainloop()