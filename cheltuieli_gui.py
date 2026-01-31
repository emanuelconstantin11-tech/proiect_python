import tkinter as tk

def calculeaza():
    try:
        # Citim valorile introduse de utilizator
        transport_val = float(transport_entry.get())
        mancare_val = float(mancare_entry.get())
        diverse_val = float(diverse_entry.get())
        total = transport_val + mancare_val + diverse_val
        # Afișăm rezultatul în fereastră
        total_label.config(text=f"Cheltuielile totale sunt: {total}")
    except ValueError:
        total_label.config(text="Te rog introdu doar numere!")

# Fereastra principală
root = tk.Tk()
root.title("Calculator Cheltuieli")

# Etichete și câmpuri input
tk.Label(root, text="Transport:").grid(row=0, column=0)
transport_entry = tk.Entry(root)
transport_entry.grid(row=0, column=1)

tk.Label(root, text="Mâncare:").grid(row=1, column=0)
mancare_entry = tk.Entry(root)
mancare_entry.grid(row=1, column=1)

tk.Label(root, text="Diverse:").grid(row=2, column=0)
diverse_entry = tk.Entry(root)
diverse_entry.grid(row=2, column=1)

# Buton pentru calcul
tk.Button(root, text="Calculează", command=calculeaza).grid(row=3, column=0, columnspan=2)

# Etichetă pentru afișarea rezultatului
total_label = tk.Label(root, text="Cheltuielile totale sunt: ")
total_label.grid(row=4, column=0, columnspan=2)

root.mainloop()