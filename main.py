import tkinter as tk
from vista_servicio import VisitaServicio
from app_tkinter import AppTkinter


def main():
    root = tk.Tk()

    servicio = VisitaServicio()  # Inyección de dependencia
    app = AppTkinter(root, servicio)

    root.mainloop()


if __name__ == "__main__":
    main() 