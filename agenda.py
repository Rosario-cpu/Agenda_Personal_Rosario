"""
PROYECTO: Agenda Personal con Interfaz Gráfica
AUTORA: Rosario Chamba
DESCRIPCIÓN: Aplicación desarrollada en Python utilizando Tkinter para la
gestión de eventos personales, permitiendo agregar, visualizar y eliminar registros.
Realizado para la asignatura de Programación de la Universidad Estatal Amazónica.
"""

import tkinter as tk
from tkinter import messagebox, ttk
from tkcalendar import DateEntry  # Widget para selección de fecha


class AgendaRosario:
    def __init__(self, root):
        self.root = root
        # TÍTULO DE LA VENTANA CON TU NOMBRE
        self.root.title("Agenda Personal - Rosario Chamba")
        self.root.geometry("650x550")  # Un poco más alta para la etiqueta

        # MENSAJE DE BIENVENIDA PERSONALIZADO AL INICIAR
        messagebox.showinfo("¡Hola Rosario!",
                            "¡Bienvenida a tu Agenda Personal! \nVamos a organizar tus actividades de la UEA.")

        # --- ORGANIZACIÓN POR CONTENEDORES (FRAMES) ---
        # Frame para la entrada de datos (arriba)
        self.frame_entrada = tk.LabelFrame(self.root, text=" 📝 Registrar Evento ", font=("Arial", 10, "bold"), padx=10,
                                           pady=10)
        self.frame_entrada.pack(padx=20, pady=10, fill="x")

        # Frame para la tabla de visualización (centro)
        self.frame_lista = tk.LabelFrame(self.root, text=" 📅 Lista de Tareas ", font=("Arial", 10, "bold"), padx=10,
                                         pady=10)
        self.frame_lista.pack(padx=20, pady=10, fill="both", expand=True)

        # Frame para botones de acción (abajo)
        self.frame_acciones = tk.Frame(self.root, pady=10)
        self.frame_acciones.pack(fill="x", padx=20)

        # --- COMPONENTES DE INTERFAZ (WIDGETS) ---
        # Fila 0: Fecha y Hora
        tk.Label(self.frame_entrada, text="Fecha:", font=("Arial", 9)).grid(row=0, column=0, pady=5, sticky="w")
        self.ent_fecha = DateEntry(self.frame_entrada, width=12, background='darkblue',
                                   foreground='white', borderwidth=2, date_pattern='dd/mm/yyyy')
        self.ent_fecha.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.frame_entrada, text="Hora (HH:MM):", font=("Arial", 9)).grid(row=0, column=2, padx=10, pady=5,
                                                                                   sticky="w")
        self.ent_hora = tk.Entry(self.frame_entrada)
        self.ent_hora.grid(row=0, column=3, padx=5, pady=5)

        # Fila 1: Descripción
        tk.Label(self.frame_entrada, text="Descripción:", font=("Arial", 9)).grid(row=1, column=0, pady=5, sticky="w")
        self.ent_desc = tk.Entry(self.frame_entrada, width=50)
        self.ent_desc.grid(row=1, column=1, columnspan=3, padx=5, pady=5)

        # --- TABLA DE DATOS (TREEVIEW) ---
        columnas = ("fecha", "hora", "desc")
        self.tree = ttk.Treeview(self.frame_lista, columns=columnas, show='headings')

        # Definir encabezados de tabla
        self.tree.heading("fecha", text="Fecha")
        self.tree.heading("hora", text="Hora")
        self.tree.heading("desc", text="Descripción del Evento")

        # Ajustar ancho y alineación de columnas
        self.tree.column("fecha", width=100, anchor="center")
        self.tree.column("hora", width=80, anchor="center")
        self.tree.column("desc", width=350)

        # Empacar la tabla
        self.tree.pack(fill="both", expand=True)

        # --- BOTONES DE ACCIÓN ---
        # Botón para agregar (Verde)
        self.btn_add = tk.Button(self.frame_acciones, text="➕ Agregar Evento", command=self.agregar,
                                 bg="#2ecc71", fg="white", font=("Arial", 9, "bold"), width=15)
        self.btn_add.pack(side="left", padx=10)

        # Botón para eliminar (Rojo)
        self.btn_del = tk.Button(self.frame_acciones, text="🗑️ Eliminar", command=self.eliminar,
                                 bg="#e74c3c", fg="white", font=("Arial", 9, "bold"), width=10)
        self.btn_del.pack(side="left", padx=10)

        # Botón para salir (Gris)
        self.btn_exit = tk.Button(self.frame_acciones, text="🚪 Salir", command=self.salir_pro,
                                  font=("Arial", 9), width=8)
        self.btn_exit.pack(side="right", padx=10)

        # --- ETIQUETA DE AUTORÍA (MI FIRMA) ---
        # Se coloca al final de la ventana principal
        self.lbl_autor = tk.Label(self.root, text="Desarrollado por: Rosario Chamba - UEA",
                                  font=("Arial", 8, "italic"), fg="gray", anchor="e")
        self.lbl_autor.pack(side="bottom", fill="x", padx=10, pady=5)

    # --- LÓGICA DE EVENTOS (FUNCIONES) ---
    def agregar(self):
        """Función para capturar datos y mostrarlos en el TreeView"""
        fecha = self.ent_fecha.get()
        hora = self.ent_hora.get()
        desc = self.ent_desc.get()

        # Validación simple: no permitir campos vacíos
        if hora and desc:
            self.tree.insert("", "end", values=(fecha, hora, desc))
            self.ent_desc.delete(0, tk.END)  # Limpiar campo descripción
            # messagebox.showinfo("Éxito", "¡Evento agregado correctamente!") # Opcional
        else:
            messagebox.showwarning("Atención", "Por favor completa la hora y la descripción.")

    def eliminar(self):
        """Función para borrar el elemento seleccionado de la tabla"""
        item = self.tree.selection()
        if item:
            # Diálogo de confirmación antes de eliminar
            if messagebox.askyesno("Confirmar", "¿Segura que quieres borrar este evento?"):
                self.tree.delete(item)
        else:
            messagebox.showwarning("Atención", "Selecciona un evento de la lista para eliminar.")

    def salir_pro(self):
        """Mensaje de despedida antes de cerrar la aplicación"""
        messagebox.showinfo("¡Hasta luego!", "¡Buen trabajo hoy, Rosario! \nÉxitos en tus estudios en la UEA.")
        self.root.destroy()


# --- BLOQUE PRINCIPAL DE EJECUCIÓN ---
if __name__ == "__main__":
    ventana = tk.Tk()
    app = AgendaRosario(ventana)
    ventana.mainloop()
