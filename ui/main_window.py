import tkinter as tk
from tkinter import messagebox
from config.styles import THEMES
from core.validator import UIValidator


class CommandCenterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Python SSR - Mission Control")
        self.geometry("900x650")

        self.current_theme = "dark"
        self.is_connected = tk.BooleanVar(value=False)
        self.op_id = tk.StringVar()
        self.token = tk.StringVar()

        self._setup_layout()
        self.refresh_ui_colors()  # <-- Nombre cambiado aquí
        self._log_event("SISTEMA INICIADO: Esperando credenciales...")

    def _setup_layout(self):
        # 1. Header (Frame Superior)
        self.header = tk.Frame(self, height=80)
        self.header.pack(fill=tk.X, side=tk.TOP, padx=10, pady=5)

        self.lbl_title = tk.Label(self.header, text="CENTRO DE COMANDO SSR", font=("Impact", 24))
        self.lbl_title.pack(side=tk.LEFT, padx=20)

        self.btn_theme = tk.Button(self.header, text="🌓 MODO", command=self._toggle_theme)
        self.btn_theme.pack(side=tk.RIGHT, padx=20)

        # 2. Main Area (Frame Central con Grid)
        self.main_area = tk.Frame(self)
        self.main_area.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        self.main_area.columnconfigure(0, weight=1)
        self.main_area.columnconfigure(1, weight=1)

        # Panel Izquierdo: Formulario
        self.pnl_form = tk.LabelFrame(self.main_area, text=" AUTENTICACIÓN ", padx=20, pady=20)
        self.pnl_form.grid(row=0, column=0, sticky="nsew", padx=10)

        tk.Label(self.pnl_form, text="ID Operador (Solo números):").pack(anchor="w", pady=(0, 5))

        # CREACIÓN DEL ENTRY (Sin el validador todavía)
        self.ent_id = tk.Entry(self.pnl_form, textvariable=self.op_id)
        self.ent_id.pack(fill=tk.X, pady=(0, 15))

        tk.Label(self.pnl_form, text="Token de Acceso:").pack(anchor="w", pady=(0, 5))
        self.ent_token = tk.Entry(self.pnl_form, textvariable=self.token, show="*")
        self.ent_token.pack(fill=tk.X, pady=(0, 20))

        self.btn_connect = tk.Button(self.pnl_form, text="CONECTAR NODO", height=2, command=self._handle_connect)
        self.btn_connect.pack(fill=tk.X)

        # AHORA SÍ ASIGNAMOS EL VALIDADOR DESPUÉS DE CREAR EL WIDGET
        vcmd = (self.register(UIValidator.validate_numeric), '%P')
        self.ent_id.config(validate="key", validatecommand=vcmd)

        # Panel Derecho: Estado Visual (Canvas)
        self.pnl_status = tk.LabelFrame(self.main_area, text=" ESTADO DEL CORE ", padx=20, pady=20)
        self.pnl_status.grid(row=0, column=1, sticky="nsew", padx=10)

        self.canvas = tk.Canvas(self.pnl_status, width=120, height=120, highlightthickness=0)
        self.canvas.pack(pady=10)
        self.indicator = self.canvas.create_oval(10, 10, 110, 110, fill="gray")

        self.lbl_status_msg = tk.Label(self.pnl_status, text="ESTADO: STANDBY", font=("Courier", 12, "bold"))
        self.lbl_status_msg.pack()

        # 3. Footer / Log Panel (Listbox con Scrollbar)
        self.footer = tk.Frame(self, height=150)
        self.footer.pack(fill=tk.X, side=tk.BOTTOM, padx=20, pady=10)

        self.log_scroll = tk.Scrollbar(self.footer)
        self.log_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.log_box = tk.Listbox(self.footer, font=("Consolas", 10), height=6, yscrollcommand=self.log_scroll.set)
        self.log_box.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)
        self.log_scroll.config(command=self.log_box.yview)

    def _handle_connect(self):
        if not self.is_connected.get():
            # LEER DIRECTAMENTE DE LOS WIDGETS ENTRY (Evita fallos de sincronización)
            id_ingresado = self.ent_id.get().strip()
            token_ingresado = self.ent_token.get().strip()

            if not id_ingresado or not token_ingresado:
                messagebox.showwarning("Error", "Credenciales Incompletas")
                return

            self._log_event(f"AUTENTICANDO OPERADOR: {id_ingresado}...")
            self.btn_connect.config(state="disabled")
            self.canvas.itemconfig(self.indicator, fill=THEMES[self.current_theme]["info"])
            self.after(2000, self._finalize_connection)
        else:
            self._disconnect()

    def _finalize_connection(self):
        try:
            self.is_connected.set(True)
            self.btn_connect.config(state="normal", text="DESCONECTAR")
            self.lbl_status_msg.config(text="ESTADO: EN LÍNEA")
            self.canvas.itemconfig(self.indicator, fill=THEMES[self.current_theme]["accent"])
            self._log_event("NODO CONECTADO: Enlace de datos establecido.")
        except Exception as e:
            self._log_event(f"ERROR: {e}")

    def _disconnect(self):
        self.is_connected.set(False)
        self.btn_connect.config(text="CONECTAR NODO")
        self.lbl_status_msg.config(text="ESTADO: STANDBY")
        self.canvas.itemconfig(self.indicator, fill="gray")
        self._log_event("DESCONEXIÓN: Enlace finalizado por el usuario.")

    def _log_event(self, msg):
        self.log_box.insert(tk.END, f" > {msg}")
        self.log_box.see(tk.END)

    def _toggle_theme(self):
        self.current_theme = "light" if self.current_theme == "dark" else "dark"
        self.refresh_ui_colors()  # <-- Nombre cambiado aquí
        self._log_event(f"TEMA ACTUALIZADO: Modo {self.current_theme.capitalize()}")

    def refresh_ui_colors(self):  # <-- Nombre cambiado aquí
        colors = THEMES[self.current_theme]
        self.config(bg=colors["bg"])

        widgets = [self.header, self.main_area, self.footer, self.pnl_form, self.pnl_status,
                   self.lbl_title, self.lbl_status_msg]

        for w in widgets:
            w.config(bg=colors["bg"])
            if hasattr(w, 'config') and 'fg' in w.keys():
                w.config(fg=colors["fg"])

        self.canvas.config(bg=colors["bg"])
        self.log_box.config(bg=colors["panel"], fg=colors["fg"])
        self.btn_theme.config(bg=colors["panel"], fg=colors["fg"])