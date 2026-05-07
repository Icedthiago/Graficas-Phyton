# -*- coding: utf-8 -*-
"""
Created on Wed May  6 19:10:15 2026

@author: Dell
"""

import customtkinter as ctk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib
matplotlib.use("TkAgg")

# Apariencia
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Colores de la grafica
COLOR_BG        = "#1a1a2e"
COLOR_PANEL     = "#16213e"
COLOR_CARD      = "#0f3460"
COLOR_ACCENT    = "#e94560"
COLOR_ACCENT2   = "#53d8fb"
COLOR_TEXT      = "#eaeaea"
COLOR_SUBTEXT   = "#a0a0b0"
COLOR_SUCCESS   = "#4ecca3"
COLOR_ERROR     = "#ff6b6b"
COLOR_GRID      = "#2a2a4a"

PLOT_COLORS = ["#e94560", "#53d8fb", "#4ecca3", "#f5a623", "#bd93f9",
               "#ff79c6", "#50fa7b", "#ffb86c", "#8be9fd", "#ff5555"]


class FuncionLinealApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Graficador de Funciones Lineales  —  f(x) = mx + b")
        self.geometry("1100x700")
        self.minsize(900, 600)
        self.configure(fg_color=COLOR_BG)

        # Lista de funciones agregadas
        self.funciones: list[dict] = []   # [{"m": float, "b": float, "label": str}]

        self._build_ui()

    # interfaz
    def _build_ui(self):
        # ── Layout principal: panel izquierdo + gráfica derecha ──────────────
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Panel de control (izquierda)
        self.panel = ctk.CTkFrame(self, width=300, fg_color=COLOR_PANEL,
                                  corner_radius=0)
        self.panel.grid(row=0, column=0, sticky="nsew")
        self.panel.grid_propagate(False)
        self._build_panel()

        # Área de la gráfica (derecha)
        self.graph_frame = ctk.CTkFrame(self, fg_color=COLOR_BG, corner_radius=0)
        self.graph_frame.grid(row=0, column=1, sticky="nsew", padx=(4, 0))
        self._build_graph()

    # ──── Panel izquierdo ─────────────────────────────────────────────────────
    def _build_panel(self):
        p = self.panel
        p.grid_columnconfigure(0, weight=1)

        # Título
        ctk.CTkLabel(p, text="f(x) = mx + b",
                     font=ctk.CTkFont(family="Courier", size=22, weight="bold"),
                     text_color=COLOR_ACCENT).grid(row=0, column=0,
                                                   padx=20, pady=(24, 4))
        ctk.CTkLabel(p, text="Graficador de Funciones Lineales",
                     font=ctk.CTkFont(size=12),
                     text_color=COLOR_SUBTEXT).grid(row=1, column=0,
                                                    padx=20, pady=(0, 20))

        # ── Tarjeta de entrada ────────────────────────────────────────────────
        card = ctk.CTkFrame(p, fg_color=COLOR_CARD, corner_radius=12)
        card.grid(row=2, column=0, padx=16, pady=8, sticky="ew")
        card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(card, text="Pendiente  (m)",
                     font=ctk.CTkFont(size=13, weight="bold"),
                     text_color=COLOR_ACCENT2).grid(row=0, column=0,
                                                    padx=16, pady=(14, 2),
                                                    sticky="w")
        self.entry_m = ctk.CTkEntry(card, placeholder_text="Ej: 2  o  -0.5",
                                    height=38,
                                    font=ctk.CTkFont(family="Courier", size=14),
                                    border_color=COLOR_ACCENT2,
                                    fg_color="#0a2744")
        self.entry_m.grid(row=1, column=0, padx=16, pady=(0, 10), sticky="ew")

        ctk.CTkLabel(card, text="Término independiente  (b)",
                     font=ctk.CTkFont(size=13, weight="bold"),
                     text_color=COLOR_ACCENT2).grid(row=2, column=0,
                                                    padx=16, pady=(4, 2),
                                                    sticky="w")
        self.entry_b = ctk.CTkEntry(card, placeholder_text="Ej: 3  o  -1",
                                    height=38,
                                    font=ctk.CTkFont(family="Courier", size=14),
                                    border_color=COLOR_ACCENT2,
                                    fg_color="#0a2744")
        self.entry_b.grid(row=3, column=0, padx=16, pady=(0, 16), sticky="ew")

        # ── Rango X ───────────────────────────────────────────────────────────
        rango_frame = ctk.CTkFrame(p, fg_color=COLOR_CARD, corner_radius=12)
        rango_frame.grid(row=3, column=0, padx=16, pady=8, sticky="ew")
        rango_frame.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(rango_frame, text="Rango de X",
                     font=ctk.CTkFont(size=13, weight="bold"),
                     text_color=COLOR_ACCENT2).grid(row=0, column=0,
                                                    columnspan=2, padx=16,
                                                    pady=(14, 2), sticky="w")
        self.entry_xmin = ctk.CTkEntry(rango_frame, placeholder_text="x mín  (−10)",
                                       height=34,
                                       font=ctk.CTkFont(family="Courier", size=13),
                                       fg_color="#0a2744")
        self.entry_xmin.grid(row=1, column=0, padx=(16, 6), pady=(0, 14),
                             sticky="ew")
        self.entry_xmax = ctk.CTkEntry(rango_frame, placeholder_text="x máx  (10)",
                                       height=34,
                                       font=ctk.CTkFont(family="Courier", size=13),
                                       fg_color="#0a2744")
        self.entry_xmax.grid(row=1, column=1, padx=(6, 16), pady=(0, 14),
                             sticky="ew")

        # ── Botones ───────────────────────────────────────────────────────────
        btn_frame = ctk.CTkFrame(p, fg_color="transparent")
        btn_frame.grid(row=4, column=0, padx=16, pady=8, sticky="ew")
        btn_frame.grid_columnconfigure((0, 1), weight=1)

        self.btn_add = ctk.CTkButton(btn_frame, text="＋ Agregar",
                                     font=ctk.CTkFont(size=13, weight="bold"),
                                     height=38, corner_radius=8,
                                     fg_color=COLOR_ACCENT,
                                     hover_color="#c73652",
                                     command=self._agregar_funcion)
        self.btn_add.grid(row=0, column=0, padx=(0, 4), sticky="ew")

        self.btn_clear = ctk.CTkButton(btn_frame, text="🗑 Limpiar",
                                       font=ctk.CTkFont(size=13, weight="bold"),
                                       height=38, corner_radius=8,
                                       fg_color="#333355",
                                       hover_color="#555577",
                                       command=self._limpiar_todo)
        self.btn_clear.grid(row=0, column=1, padx=(4, 0), sticky="ew")

        self.btn_plot = ctk.CTkButton(p, text="📈  Graficar",
                                      font=ctk.CTkFont(size=15, weight="bold"),
                                      height=44, corner_radius=10,
                                      fg_color=COLOR_SUCCESS,
                                      hover_color="#33aa80",
                                      text_color="#0d1117",
                                      command=self._graficar)
        self.btn_plot.grid(row=5, column=0, padx=16, pady=(4, 0), sticky="ew")

        # ── Mensaje de estado ─────────────────────────────────────────────────
        self.lbl_status = ctk.CTkLabel(p, text="",
                                       font=ctk.CTkFont(size=12),
                                       wraplength=260, justify="left")
        self.lbl_status.grid(row=6, column=0, padx=16, pady=(8, 4), sticky="w")

        # ── Lista de funciones agregadas ──────────────────────────────────────
        ctk.CTkLabel(p, text="Funciones en cola",
                     font=ctk.CTkFont(size=12, weight="bold"),
                     text_color=COLOR_SUBTEXT).grid(row=7, column=0,
                                                    padx=16, pady=(12, 2),
                                                    sticky="w")
        self.lista_frame = ctk.CTkScrollableFrame(p, height=160,
                                                  fg_color=COLOR_GRID,
                                                  corner_radius=8)
        self.lista_frame.grid(row=8, column=0, padx=16, pady=(0, 16),
                              sticky="ew")
        self.lista_frame.grid_columnconfigure(0, weight=1)

    # ──── Área de gráfica ─────────────────────────────────────────────────────
    def _build_graph(self):
        self.fig, self.ax = plt.subplots(figsize=(7, 6),
                                         facecolor=COLOR_BG)
        self._estilizar_axes()

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.graph_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True,
                                        padx=12, pady=12)
        self.canvas.draw()

    def _estilizar_axes(self):
        ax = self.ax
        ax.set_facecolor(COLOR_PANEL)
        ax.tick_params(colors=COLOR_SUBTEXT)
        ax.xaxis.label.set_color(COLOR_SUBTEXT)
        ax.yaxis.label.set_color(COLOR_SUBTEXT)
        ax.title.set_color(COLOR_TEXT)
        for spine in ax.spines.values():
            spine.set_edgecolor(COLOR_GRID)
        ax.grid(True, color=COLOR_GRID, linestyle="--", linewidth=0.6, alpha=0.8)

    # ──────────────────────────────────────────────────────────────────────────
    #  Validación
    # ──────────────────────────────────────────────────────────────────────────
    def _validar_numero(self, texto: str, nombre: str):
        """Devuelve (valor_float, None) o (None, mensaje_error)."""
        t = texto.strip()
        if not t:
            return None, f"⚠  El campo '{nombre}' está vacío."
        try:
            return float(t), None
        except ValueError:
            return None, (f"✗  '{t}' no es un número válido para '{nombre}'.\n"
                          "   Use dígitos, punto decimal o signo negativo.")

    def _validar_rango(self, xmin_txt: str, xmax_txt: str):
        """Devuelve (xmin, xmax, None) o (None, None, error)."""
        # Valores por defecto si están vacíos
        xmin_txt = xmin_txt.strip() or "-10"
        xmax_txt = xmax_txt.strip() or "10"

        xmin, err = self._validar_numero(xmin_txt, "x mín")
        if err:
            return None, None, err
        xmax, err = self._validar_numero(xmax_txt, "x máx")
        if err:
            return None, None, err

        if xmin >= xmax:
            return None, None, "⚠  'x mín' debe ser menor que 'x máx'."
        if abs(xmax - xmin) < 1e-9:
            return None, None, "⚠  El rango de X es demasiado pequeño."
        return xmin, xmax, None

    # ──────────────────────────────────────────────────────────────────────────
    #  Acciones
    # ──────────────────────────────────────────────────────────────────────────
    def _set_status(self, msg: str, ok: bool = True):
        color = COLOR_SUCCESS if ok else COLOR_ERROR
        self.lbl_status.configure(text=msg, text_color=color)

    def _agregar_funcion(self):
        m, err = self._validar_numero(self.entry_m.get(), "m (pendiente)")
        if err:
            self._set_status(err, ok=False)
            return
        b, err = self._validar_numero(self.entry_b.get(), "b (término ind.)")
        if err:
            self._set_status(err, ok=False)
            return

        label = f"f(x) = {m:g}x + {b:g}" if b >= 0 else f"f(x) = {m:g}x - {abs(b):g}"
        self.funciones.append({"m": m, "b": b, "label": label})

        # Mostrar en la lista
        idx = len(self.funciones) - 1
        color = PLOT_COLORS[idx % len(PLOT_COLORS)]
        fila = ctk.CTkFrame(self.lista_frame, fg_color=COLOR_CARD,
                            corner_radius=6)
        fila.grid(row=idx, column=0, padx=4, pady=3, sticky="ew")
        fila.grid_columnconfigure(0, weight=1)
        dot = "●"
        ctk.CTkLabel(fila,
                     text=f"  {dot}  {label}",
                     font=ctk.CTkFont(family="Courier", size=12),
                     text_color=color, anchor="w").grid(row=0, column=0,
                                                        padx=6, pady=4,
                                                        sticky="ew")

        self.entry_m.delete(0, "end")
        self.entry_b.delete(0, "end")
        self._set_status(f"✔  Función '{label}' agregada.", ok=True)

    def _graficar(self):
        if not self.funciones:
            self._set_status("⚠  Agrega al menos una función antes de graficar.",
                             ok=False)
            return

        xmin, xmax, err = self._validar_rango(self.entry_xmin.get(),
                                               self.entry_xmax.get())
        if err:
            self._set_status(err, ok=False)
            return

        # Limpiar axes y re-estilizar
        self.ax.cla()
        self._estilizar_axes()

        x = np.linspace(xmin, xmax, 500)

        for i, fn in enumerate(self.funciones):
            color = PLOT_COLORS[i % len(PLOT_COLORS)]
            f = lambda x, m=fn["m"], b=fn["b"]: m * x + b
            self.ax.plot(x, f(x), color=color, linewidth=2.2,
                         label=fn["label"])

        # Ejes centrales (origen)
        self.ax.axhline(0, color=COLOR_SUBTEXT, linewidth=0.8, linestyle="-")
        self.ax.axvline(0, color=COLOR_SUBTEXT, linewidth=0.8, linestyle="-")

        self.ax.set_xlabel("x", fontsize=12)
        self.ax.set_ylabel("f(x)", fontsize=12)
        self.ax.set_title("Funciones Lineales  f(x) = mx + b",
                          fontsize=14, pad=12)
        self.ax.legend(loc="best",
                       facecolor=COLOR_CARD,
                       edgecolor=COLOR_GRID,
                       labelcolor=COLOR_TEXT,   
                       fontsize=11)

        self.canvas.draw()
        self._set_status(f"✔  Gráfica generada con {len(self.funciones)} función(es).",
                         ok=True)

    def _limpiar_todo(self):
        self.funciones.clear()
        # Eliminar filas de la lista visual
        for widget in self.lista_frame.winfo_children():
            widget.destroy()
        # Limpiar gráfica
        self.ax.cla()
        self._estilizar_axes()
        self.canvas.draw()
        self.entry_m.delete(0, "end")
        self.entry_b.delete(0, "end")
        self._set_status("🗑  Lista limpiada.", ok=True)


# ─── Punto de entrada ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = FuncionLinealApp()
    app.mainloop()