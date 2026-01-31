import tkinter as tk
def salut():
    nume = entry.get ()
    label.config(text=f"Salut, {nume}!")
    # fereastra 
    root = tk.Tk()
    root.title ("prima aplicatie")
    root.geometry("300x150")
    # input 
    entry = tk.Entry(root)
    entry.pack(pady=10)
    #buton
    button = tk.button(root, text="saluta", command=salut)
    button.pack()
    #text rezultat
    label+tk.label(root, text="")
    label.pack(pady=10)
    root.mainloop()
    