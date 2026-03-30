import tkinter as tk
from tkinter import ttk, messagebox
import datetime


class Tarea:
    """Clase para representar una tarea"""

    def __init__(self, texto, id_tarea):
        self.id = id_tarea
        self.texto = texto
        self.completada = False
        self.fecha_creacion = datetime.datetime.now()
        self.fecha_completacion = None

    def marcar_completada(self):
        """Marca la tarea como completada"""
        self.completada = True
        self.fecha_completacion = datetime.datetime.now()

    def desmarcar_completada(self):
        """Desmarca la tarea como completada"""
        self.completada = False
        self.fecha_completacion = None

    def toggle_completada(self):
        """Alterna el estado de completada de la tarea"""
        if self.completada:
            self.desmarcar_completada()
        else:
            self.marcar_completada()


class GestorTareasAtajos:
    """Aplicación de gestión de tareas con atajos de teclado"""

    def __init__(self, root):
        self.root = root
        self.root.title("📋 Gestor de Tareas - Atajos de Teclado")
        self.root.geometry("650x550")
        self.root.resizable(True, True)

        # Configurar estilo
        self.style = ttk.Style()
        self.style.theme_use('clam')

        # Variables de la aplicación
        self.tareas = []
        self.siguiente_id = 1

        # Crear componentes de la interfaz
        self.crear_widgets()

        # Configurar atajos de teclado
        self.configurar_atajos_teclado()

        # Cargar tareas de ejemplo
        self.cargar_tareas_ejemplo()

        # Actualizar lista
        self.actualizar_lista_tareas()

        # Enfocar campo de entrada
        self.campo_entrada.focus_set()

    def crear_widgets(self):
        """Crea todos los componentes de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)

        # Frame de título y atajos
        self.crear_frame_titulo(main_frame)

        # Frame de entrada
        self.crear_frame_entrada(main_frame)

        # Frame de lista de tareas
        self.crear_frame_lista(main_frame)

        # Frame de botones
        self.crear_frame_botones(main_frame)

        # Frame de información
        self.crear_frame_info(main_frame)

        # Barra de estado
        self.crear_barra_estado(main_frame)

    def crear_frame_titulo(self, parent):
        """Crea el frame con título y atajos"""
        title_frame = ttk.Frame(parent)
        title_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 15))

        # Título principal
        title_label = ttk.Label(title_frame, text="📋 Gestor de Tareas",
                                font=('Arial', 16, 'bold'))
        title_label.pack()

        # Subtítulo
        subtitle_label = ttk.Label(title_frame,
                                   text="Gestión eficiente con atajos de teclado",
                                   font=('Arial', 10), foreground='gray')
        subtitle_label.pack()

        # Frame de atajos
        atajos_frame = ttk.LabelFrame(title_frame, text="⌨️ Atajos de Teclado", padding="5")
        atajos_frame.pack(fill=tk.X, pady=(10, 0))

        # Grid para atajos
        atajos_grid = ttk.Frame(atajos_frame)
        atajos_grid.pack()

        # Primera fila de atajos
        ttk.Label(atajos_grid, text="Enter: Añadir", font=('Arial', 9)).grid(row=0, column=0, padx=5)
        ttk.Label(atajos_grid, text="C: Completar", font=('Arial', 9)).grid(row=0, column=1, padx=5)
        ttk.Label(atajos_grid, text="D: Eliminar", font=('Arial', 9)).grid(row=0, column=2, padx=5)
        ttk.Label(atajos_grid, text="Space: Toggle", font=('Arial', 9)).grid(row=0, column=3, padx=5)

        # Segunda fila de atajos
        ttk.Label(atajos_grid, text="↑↓: Navegar", font=('Arial', 9)).grid(row=1, column=0, padx=5)
        ttk.Label(atajos_grid, text="A: Seleccionar Todo", font=('Arial', 9)).grid(row=1, column=1, padx=5)
        ttk.Label(atajos_grid, text="L: Limpiar", font=('Arial', 9)).grid(row=1, column=2, padx=5)
        ttk.Label(atajos_grid, text="Esc: Salir", font=('Arial', 9)).grid(row=1, column=3, padx=5)

    def crear_frame_entrada(self, parent):
        """Crea el frame para entrada de nuevas tareas"""
        entrada_frame = ttk.LabelFrame(parent, text="📝 Nueva Tarea", padding="10")
        entrada_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))

        # Configurar columnas
        entrada_frame.columnconfigure(0, weight=1)

        # Campo de entrada
        self.campo_entrada = ttk.Entry(entrada_frame, font=('Arial', 11))
        self.campo_entrada.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))

        # Botón añadir
        self.boton_anadir = ttk.Button(entrada_frame, text="➕ Añadir (Enter)",
                                       command=self.anadir_tarea)
        self.boton_anadir.grid(row=0, column=1)

        # Bind para tecla Enter
        self.campo_entrada.bind('<Return>', lambda event: self.anadir_tarea())

    def crear_frame_lista(self, parent):
        """Crea el frame para mostrar la lista de tareas"""
        lista_frame = ttk.LabelFrame(parent, text="📋 Lista de Tareas", padding="10")
        lista_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 15))

        # Configurar grid
        lista_frame.columnconfigure(0, weight=1)
        lista_frame.rowconfigure(0, weight=1)

        # Crear Listbox para mostrar tareas
        self.lista_tareas = tk.Listbox(lista_frame, font=('Arial', 10),
                                       selectmode=tk.MULTIPLE, height=15)
        self.lista_tareas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Scrollbar
        scrollbar = ttk.Scrollbar(lista_frame, orient=tk.VERTICAL,
                                  command=self.lista_tareas.yview)
        self.lista_tareas.configure(yscrollcommand=scrollbar.set)

        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        # Configurar colores para diferentes estados
        self.lista_tareas.configure(selectbackground='#0078d4', selectforeground='white')

        # Bind para eventos de selección
        self.lista_tareas.bind('<<ListboxSelect>>', self.on_seleccion_tarea)

    def crear_frame_botones(self, parent):
        """Crea el frame con los botones de acción"""
        botones_frame = ttk.Frame(parent)
        botones_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        # Botones principales
        self.boton_completar = ttk.Button(botones_frame, text="✓ Completar (C)",
                                          command=self.marcar_completada, state='disabled')
        self.boton_completar.pack(side=tk.LEFT, padx=5)

        self.boton_eliminar = ttk.Button(botones_frame, text="🗑️ Eliminar (D)",
                                         command=self.eliminar_tarea, state='disabled')
        self.boton_eliminar.pack(side=tk.LEFT, padx=5)

        # Botones auxiliares
        ttk.Button(botones_frame, text="🔄 Toggle (Space)",
                   command=self.toggle_estado).pack(side=tk.LEFT, padx=5)

        ttk.Button(botones_frame, text="🧹 Limpiar Completadas",
                   command=self.limpiar_completadas).pack(side=tk.LEFT, padx=5)

    def crear_frame_info(self, parent):
        """Crea el frame con información y estadísticas"""
        info_frame = ttk.Frame(parent)
        info_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        # Estadísticas
        stats_frame = ttk.LabelFrame(info_frame, text="📊 Estadísticas", padding="5")
        stats_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.label_total = ttk.Label(stats_frame, text="Total: 0",
                                     font=('Arial', 10, 'bold'))
        self.label_total.pack(side=tk.LEFT, padx=10)

        self.label_pendientes = ttk.Label(stats_frame, text="🔄 Pendientes: 0",
                                          font=('Arial', 10), foreground='orange')
        self.label_pendientes.pack(side=tk.LEFT, padx=10)

        self.label_completadas = ttk.Label(stats_frame, text="✅ Completadas: 0",
                                           font=('Arial', 10), foreground='green')
        self.label_completadas.pack(side=tk.LEFT, padx=10)

    def crear_barra_estado(self, parent):
        """Crea la barra de estado"""
        self.barra_estado = ttk.Label(parent, text="🚀 Listo para usar - Escribe una tarea y presiona Enter",
                                      relief=tk.SUNKEN, anchor=tk.W)
        self.barra_estado.grid(row=5, column=0, sticky=(tk.W, tk.E))

    def configurar_atajos_teclado(self):
        """Configura todos los atajos de teclado"""
        # Atajos globales
        self.root.bind('<Return>', lambda event: self.anadir_tarea())
        self.root.bind('<c>', lambda event: self.marcar_completada())
        self.root.bind('<C>', lambda event: self.marcar_completada())
        self.root.bind('<d>', lambda event: self.eliminar_tarea())
        self.root.bind('<D>', lambda event: self.eliminar_tarea())
        self.root.bind('<Delete>', lambda event: self.eliminar_tarea())
        self.root.bind('<space>', lambda event: self.toggle_estado())
        self.root.bind('<Escape>', lambda event: self.cerrar_aplicacion())
        self.root.bind('<a>', lambda event: self.seleccionar_todo())
        self.root.bind('<A>', lambda event: self.seleccionar_todo())
        self.root.bind('<l>', lambda event: self.limpiar_seleccion())
        self.root.bind('<L>', lambda event: self.limpiar_seleccion())

        # Navegación con flechas
        self.root.bind('<Up>', lambda event: self.navegar_arriba())
        self.root.bind('<Down>', lambda event: self.navegar_abajo())
        self.root.bind('<Prior>', lambda event: self.navegar_pagina_arriba())
        self.root.bind('<Next>', lambda event: self.navegar_pagina_abajo())
        self.root.bind('<Home>', lambda event: self.navegar_inicio())
        self.root.bind('<End>', lambda event: self.navegar_fin())

        # Atajos específicos para el campo de entrada
        self.campo_entrada.bind('<Return>', lambda event: self.anadir_tarea())

    def anadir_tarea(self):
        """Añade una nueva tarea a la lista"""
        texto = self.campo_entrada.get().strip()

        if not texto:
            self.barra_estado.config(text="⚠️ Por favor ingresa una descripción para la tarea")
            self.campo_entrada.focus_set()
            return

        # Crear nueva tarea
        tarea = Tarea(texto, self.siguiente_id)
        self.siguiente_id += 1

        # Agregar a la lista
        self.tareas.append(tarea)

        # Actualizar visualización
        self.actualizar_lista_tareas()

        # Limpiar campo de entrada
        self.campo_entrada.delete(0, tk.END)
        self.campo_entrada.focus_set()

        # Actualizar barra de estado
        self.barra_estado.config(text=f"✅ Tarea añadida: '{texto}'")

        # Seleccionar la nueva tarea
        self.seleccionar_ultima_tarea()

    def marcar_completada(self):
        """Marca la tarea seleccionada como completada"""
        seleccion = self.lista_tareas.curselection()

        if not seleccion:
            self.barra_estado.config(text="⚠️ Por favor selecciona una tarea para marcar como completada")
            return

        # Obtener índices seleccionados y marcar tareas
        tareas_modificadas = []
        for idx in seleccion:
            if idx < len(self.tareas):
                tarea = self.tareas[idx]
                if not tarea.completada:
                    tarea.marcar_completada()
                    tareas_modificadas.append(tarea.texto)

        if tareas_modificadas:
            self.actualizar_lista_tareas()
            self.barra_estado.config(text=f"✅ {len(tareas_modificadas)} tarea(s) marcada(s) como completada(s)")
            # Re-seleccionar las mismas tareas
            for idx in seleccion:
                if idx < self.lista_tareas.size():
                    self.lista_tareas.selection_set(idx)
        else:
            self.barra_estado.config(text="ℹ️ Las tareas seleccionadas ya están completadas")

    def toggle_estado(self):
        """Alterna el estado de las tareas seleccionadas"""
        seleccion = self.lista_tareas.curselection()

        if not seleccion:
            self.barra_estado.config(text="⚠️ Por favor selecciona una tarea para alternar su estado")
            return

        # Obtener índices seleccionados y alternar tareas
        tareas_pendientes = []
        tareas_completadas = []

        for idx in seleccion:
            if idx < len(self.tareas):
                tarea = self.tareas[idx]
                tarea.toggle_completada()
                if tarea.completada:
                    tareas_completadas.append(tarea.texto)
                else:
                    tareas_pendientes.append(tarea.texto)

        self.actualizar_lista_tareas()

        # Mensaje informativo
        mensaje = f"⚡ "
        if tareas_pendientes:
            mensaje += f"{len(tareas_pendientes)} marcada(s) como pendiente(s)"
        if tareas_completadas:
            if tareas_pendientes:
                mensaje += ", "
            mensaje += f"{len(tareas_completadas)} marcada(s) como completada(s)"

        self.barra_estado.config(text=mensaje)

        # Re-seleccionar las mismas tareas
        for idx in seleccion:
            if idx < self.lista_tareas.size():
                self.lista_tareas.selection_set(idx)

    def eliminar_tarea(self):
        """Elimina las tareas seleccionadas"""
        seleccion = self.lista_tareas.curselection()

        if not seleccion:
            self.barra_estado.config(text="⚠️ Por favor selecciona una tarea para eliminar")
            return

        # Obtener información de las tareas a eliminar
        tareas_a_eliminar = []
        for idx in sorted(seleccion, reverse=True):  # Orden inverso para no afectar índices
            if idx < len(self.tareas):
                tareas_a_eliminar.append(self.tareas[idx].texto)
                del self.tareas[idx]

        if tareas_a_eliminar:
            self.actualizar_lista_tareas()
            self.barra_estado.config(text=f"🗑️ {len(tareas_a_eliminar)} tarea(s) eliminada(s)")
        else:
            self.barra_estado.config(text="ℹ️ No hay tareas seleccionadas para eliminar")

    def limpiar_completadas(self):
        """Elimina todas las tareas completadas"""
        completadas = [t for t in self.tareas if t.completada]

        if not completadas:
            messagebox.showinfo("Información", "No hay tareas completadas para eliminar")
            return

        resultado = messagebox.askyesno("Confirmar Eliminación",
                                        f"¿Estás seguro de que deseas eliminar {len(completadas)} tarea(s) completada(s)?")

        if resultado:
            self.tareas = [t for t in self.tareas if not t.completada]
            self.actualizar_lista_tareas()
            self.barra_estado.config(text=f"🧹 {len(completadas)} tarea(s) completada(s) eliminada(s)")

    def seleccionar_todo(self):
        """Selecciona todas las tareas"""
        self.lista_tareas.selection_set(0, tk.END)
        self.on_seleccion_tarea(None)
        self.barra_estado.config(text="✅ Todas las tareas seleccionadas")

    def limpiar_seleccion(self):
        """Limpia la selección actual"""
        self.lista_tareas.selection_clear(0, tk.END)
        self.boton_completar.config(state='disabled')
        self.boton_eliminar.config(state='disabled')
        self.barra_estado.config(text="🔄 Selección limpiada")
        self.campo_entrada.focus_set()

    def navegar_arriba(self):
        """Navega hacia arriba en la lista"""
        if self.lista_tareas.size() > 0:
            seleccion = self.lista_tareas.curselection()
            if not seleccion:
                self.lista_tareas.selection_set(0)
            else:
                idx_actual = seleccion[0]
                if idx_actual > 0:
                    self.lista_tareas.selection_clear(idx_actual)
                    self.lista_tareas.selection_set(idx_actual - 1)
                    self.lista_tareas.see(idx_actual - 1)
            self.on_seleccion_tarea(None)

    def navegar_abajo(self):
        """Navega hacia abajo en la lista"""
        if self.lista_tareas.size() > 0:
            seleccion = self.lista_tareas.curselection()
            if not seleccion:
                self.lista_tareas.selection_set(0)
            else:
                idx_actual = seleccion[0]
                if idx_actual < self.lista_tareas.size() - 1:
                    self.lista_tareas.selection_clear(idx_actual)
                    self.lista_tareas.selection_set(idx_actual + 1)
                    self.lista_tareas.see(idx_actual + 1)
            self.on_seleccion_tarea(None)

    def navegar_pagina_arriba(self):
        """Navega una página hacia arriba"""
        if self.lista_tareas.size() > 0:
            seleccion = self.lista_tareas.curselection()
            if not seleccion:
                self.lista_tareas.selection_set(0)
            else:
                idx_actual = seleccion[0]
                nuevo_idx = max(0, idx_actual - 10)
                self.lista_tareas.selection_clear(idx_actual)
                self.lista_tareas.selection_set(nuevo_idx)
                self.lista_tareas.see(nuevo_idx)
            self.on_seleccion_tarea(None)

    def navegar_pagina_abajo(self):
        """Navega una página hacia abajo"""
        if self.lista_tareas.size() > 0:
            seleccion = self.lista_tareas.curselection()
            if not seleccion:
                self.lista_tareas.selection_set(0)
            else:
                idx_actual = seleccion[0]
                nuevo_idx = min(self.lista_tareas.size() - 1, idx_actual + 10)
                self.lista_tareas.selection_clear(idx_actual)
                self.lista_tareas.selection_set(nuevo_idx)
                self.lista_tareas.see(nuevo_idx)
            self.on_seleccion_tarea(None)

    def navegar_inicio(self):
        """Navega al inicio de la lista"""
        if self.lista_tareas.size() > 0:
            self.lista_tareas.selection_clear(0, tk.END)
            self.lista_tareas.selection_set(0)
            self.lista_tareas.see(0)
            self.on_seleccion_tarea(None)

    def navegar_fin(self):
        """Navega al final de la lista"""
        if self.lista_tareas.size() > 0:
            ultimo_idx = self.lista_tareas.size() - 1
            self.lista_tareas.selection_clear(0, tk.END)
            self.lista_tareas.selection_set(ultimo_idx)
            self.lista_tareas.see(ultimo_idx)
            self.on_seleccion_tarea(None)

    def seleccionar_ultima_tarea(self):
        """Selecciona la última tarea añadida"""
        if self.lista_tareas.size() > 0:
            ultimo_idx = self.lista_tareas.size() - 1
            self.lista_tareas.selection_clear(0, tk.END)
            self.lista_tareas.selection_set(ultimo_idx)
            self.lista_tareas.see(ultimo_idx)
            self.on_seleccion_tarea(None)

    def actualizar_lista_tareas(self):
        """Actualiza la visualización de la lista de tareas"""
        # Limpiar lista actual
        self.lista_tareas.delete(0, tk.END)

        # Ordenar tareas: pendientes primero, luego completadas
        tareas_ordenadas = sorted(self.tareas, key=lambda x: (x.completada, x.fecha_creacion))

        # Agregar tareas al Listbox con formato visual
        for tarea in tareas_ordenadas:
            # Formato según estado
            if tarea.completada:
                texto_mostrar = f"✅ {tarea.texto}"
            else:
                texto_mostrar = f"🔄 {tarea.texto}"

            self.lista_tareas.insert(tk.END, texto_mostrar)

        # Configurar colores para tareas completadas
        for i, tarea in enumerate(tareas_ordenadas):
            if tarea.completada:
                self.lista_tareas.itemconfig(i, {'fg': 'gray'})
            else:
                self.lista_tareas.itemconfig(i, {'fg': 'black'})

        # Actualizar estadísticas
        self.actualizar_estadisticas()

    def actualizar_estadisticas(self):
        """Actualiza las estadísticas de tareas"""
        total = len(self.tareas)
        completadas = len([t for t in self.tareas if t.completada])
        pendientes = total - completadas

        self.label_total.config(text=f"Total: {total}")
        self.label_pendientes.config(text=f"🔄 Pendientes: {pendientes}")
        self.label_completadas.config(text=f"✅ Completadas: {completadas}")

    def on_seleccion_tarea(self, event):
        """Maneja el evento de selección de tareas"""
        seleccion = self.lista_tareas.curselection()

        if seleccion:
            self.boton_completar.config(state='normal')
            self.boton_eliminar.config(state='normal')

            # Mostrar información en barra de estado
            if len(seleccion) == 1:
                idx = seleccion[0]
                if idx < len(self.tareas):
                    tarea = self.tareas[idx]
                    estado = "completada" if tarea.completada else "pendiente"
                    self.barra_estado.config(text=f"📍 Tarea seleccionada ({estado}): {tarea.texto}")
            else:
                self.barra_estado.config(text=f"📍 {len(seleccion)} tarea(s) seleccionada(s)")
        else:
            self.boton_completar.config(state='disabled')
            self.boton_eliminar.config(state='disabled')

    def cerrar_aplicacion(self):
        """Cierra la aplicación"""
        if self.tareas:
            resultado = messagebox.askyesno("Salir",
                                            "¿Estás seguro de que deseas salir del gestor de tareas?")
            if resultado:
                self.root.quit()
        else:
            self.root.quit()

    def cargar_tareas_ejemplo(self):
        """Carga algunas tareas de ejemplo"""
        ejemplos = [
            "Revisar correos electrónicos",
            "Preparar informe semanal",
            "Hacer pausa activa",
            "Estudiar nuevo lenguaje de programación",
            "Organizar espacio de trabajo"
        ]

        for texto in ejemplos:
            tarea = Tarea(texto, self.siguiente_id)
            self.siguiente_id += 1
            self.tareas.append(tarea)

        # Marcar algunas como completadas
        if len(self.tareas) >= 2:
            self.tareas[1].marcar_completada()
        if len(self.tareas) >= 4:
            self.tareas[3].marcar_completada()


def main():
    """Función principal para ejecutar la aplicación"""
    root = tk.Tk()
    app = GestorTareasAtajos(root)

    # Centrar ventana en pantalla
    root.update_idletasks()
    ancho = root.winfo_width()
    alto = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (ancho // 2)
    y = (root.winfo_screenheight() // 2) - (alto // 2)
    root.geometry(f'{ancho}x{alto}+{x}+{y}')

    # Iniciar bucle principal
    root.mainloop()


if __name__ == "__main__":
    main()
