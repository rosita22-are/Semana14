import tkinter as tk
from tkinter import ttk, messagebox


class AppTkinter:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio

        self.root.title("Sistema de Registro de Visitantes")
        self.root.geometry("600x400")

        self._crear_widgets()

    def _crear_widgets(self):
        # ===== FORMULARIO =====
        frame_form = tk.Frame(self.root)
        frame_form.pack(pady=10)

        tk.Label(frame_form, text="Cédula").grid(row=0, column=0)
        tk.Label(frame_form, text="Nombre").grid(row=1, column=0)
        tk.Label(frame_form, text="Motivo").grid(row=2, column=0)

        self.entry_cedula = tk.Entry(frame_form)
        self.entry_nombre = tk.Entry(frame_form)
        self.entry_motivo = tk.Entry(frame_form)

        self.entry_cedula.grid(row=0, column=1)
        self.entry_nombre.grid(row=1, column=1)
        self.entry_motivo.grid(row=2, column=1)

        # ===== BOTONES =====
        frame_btn = tk.Frame(self.root)
        frame_btn.pack(pady=10)

        tk.Button(frame_btn, text="Registrar", command=self.registrar).grid(row=0, column=0, padx=5)
        tk.Button(frame_btn, text="Eliminar", command=self.eliminar).grid(row=0, column=1, padx=5)
        tk.Button(frame_btn, text="Limpiar", command=self.limpiar_campos).grid(row=0, column=2, padx=5)

        # ===== TABLA =====
        self.tree = ttk.Treeview(self.root, columns=("Cedula", "Nombre", "Motivo"), show="headings")
        self.tree.heading("Cedula", text="Cédula")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Motivo", text="Motivo")

        self.tree.pack(fill="both", expand=True, pady=10)

    # ===== FUNCIONES =====

    def registrar(self):
        cedula = self.entry_cedula.get().strip()
        nombre = self.entry_nombre.get().strip()
        motivo = self.entry_motivo.get().strip()

        if not cedula or not nombre or not motivo:
            messagebox.showwarning("Error", "Todos los campos son obligatorios")
            return

        try:
            self.servicio.registrar_visitante(cedula, nombre, motivo)
            self.actualizar_tabla()
            self.limpiar_campos()
            messagebox.showinfo("Éxito", "Visitante registrado correctamente")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def eliminar(self):
        seleccionado = self.tree.selection()

        if not seleccionado:
            messagebox.showwarning("Error", "Seleccione un registro")
            return

        item = self.tree.item(seleccionado)
        cedula = item["values"][0]

        try:
            self.servicio.eliminar_visitante(cedula)
            self.actualizar_tabla()
            messagebox.showinfo("Éxito", "Visitante eliminado")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def actualizar_tabla(self):
        for fila in self.tree.get_children():
            self.tree.delete(fila)

        for visitante in self.servicio.obtener_visitantes():
            self.tree.insert("", "end", values=(
                visitante.cedula,
                visitante.nombre,
                visitante.motivo
            ))

    def limpiar_campos(self):
        self.entry_cedula.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_motivo.delete(0, tk.END) 