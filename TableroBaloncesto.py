"""
Tablero de baloncesto con interfaz gráfica (tkinter).

Autor: Daniel Garcia Garcia
"""
import tkinter as tk

DURACION_PERIODO = 600  # 10 minutos en segundos
TIEMPO_TIRO = 24  # segundos de posesión
PERIODOS = 4
FUENTE = ("Arial", 24)
FUENTE_BOTON = ("Arial", 18)


class BasketballScoreboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Marcador de Baloncesto")

        self.score_team_a = 0
        self.score_team_b = 0
        self.time_remaining = DURACION_PERIODO
        self.shot_clock = TIEMPO_TIRO
        self.direction = "Equipo A"
        self.periodo = 1
        self.running = False
        self._after_id = None  # tarea programada del cronómetro

        self.create_widgets()
        self.refresh()

    # --- Interfaz -------------------------------------------------------
    def create_widgets(self):
        self.periodoLabel = tk.Label(self.root, font=FUENTE)
        self.periodoLabel.pack(pady=10)
        self.label_team_a = tk.Label(self.root, font=FUENTE)
        self.label_team_a.pack(pady=10)
        self.label_team_b = tk.Label(self.root, font=FUENTE)
        self.label_team_b.pack(pady=10)
        self.label_time = tk.Label(self.root, font=FUENTE)
        self.label_time.pack(pady=10)
        self.label_shot_clock = tk.Label(self.root, font=FUENTE)
        self.label_shot_clock.pack(pady=10)

        tk.Button(self.root, text="A +1", font=FUENTE_BOTON, command=lambda: self.add_points("A", 1)).pack(side=tk.LEFT, padx=10)
        tk.Button(self.root, text="A -1", font=FUENTE_BOTON, command=lambda: self.add_points("A", -1)).pack(side=tk.LEFT, padx=10)
        tk.Button(self.root, text="B +1", font=FUENTE_BOTON, command=lambda: self.add_points("B", 1)).pack(side=tk.RIGHT, padx=10)
        tk.Button(self.root, text="B -1", font=FUENTE_BOTON, command=lambda: self.add_points("B", -1)).pack(side=tk.RIGHT, padx=10)

        self.button_change_direction = tk.Button(self.root, font=FUENTE_BOTON, command=self.change_direction)
        self.button_change_direction.pack(pady=10)
        tk.Button(self.root, text="Reiniciar tiro (24)", font=FUENTE_BOTON, command=self.reset_shot_clock).pack(pady=10)
        self.button_start_time = tk.Button(self.root, text="Iniciar Tiempo", font=FUENTE_BOTON, command=self.start_pause_timer)
        self.button_start_time.pack(pady=10)

    def refresh(self):
        minutes, seconds = divmod(self.time_remaining, 60)
        self.periodoLabel.config(text=f"Periodo: {self.periodo}")
        self.label_team_a.config(text=f"Equipo A: {self.score_team_a}")
        self.label_team_b.config(text=f"Equipo B: {self.score_team_b}")
        self.label_time.config(text=f"Tiempo restante: {minutes:02d}:{seconds:02d}")
        self.label_shot_clock.config(text=f"Tiro: {self.shot_clock}")
        self.button_change_direction.config(text=f"Cambiar Dirección ({self.direction})")

    # --- Marcador -------------------------------------------------------
    def add_points(self, equipo, puntos):
        if equipo == "A":
            self.score_team_a = max(0, self.score_team_a + puntos)
        else:
            self.score_team_b = max(0, self.score_team_b + puntos)
        self.refresh()

    def change_direction(self):
        self.direction = "Equipo B" if self.direction == "Equipo A" else "Equipo A"
        self.reset_shot_clock()

    def reset_shot_clock(self):
        self.shot_clock = TIEMPO_TIRO
        self.refresh()

    # --- Cronómetro -----------------------------------------------------
    def start_pause_timer(self):
        if self.running:
            self.running = False
            if self._after_id is not None:
                self.root.after_cancel(self._after_id)
                self._after_id = None
            self.button_start_time.config(text="Reanudar Tiempo")
        else:
            self.running = True
            self.button_start_time.config(text="Pausa")
            self._after_id = self.root.after(1000, self.tick)

    def tick(self):
        """Avanza un segundo el reloj del periodo y el de tiro."""
        self._after_id = None
        if not self.running:
            return
        self.time_remaining -= 1
        self.shot_clock = max(0, self.shot_clock - 1)
        if self.time_remaining <= 0:
            self.end_period()
        else:
            self._after_id = self.root.after(1000, self.tick)
        self.refresh()

    def end_period(self):
        self.running = False
        self.time_remaining = DURACION_PERIODO
        self.shot_clock = TIEMPO_TIRO
        if self.periodo < PERIODOS:
            self.periodo += 1
            self.button_start_time.config(text="Iniciar Tiempo")
        else:
            self.time_remaining = 0
            self.button_start_time.config(text="Partido terminado", state=tk.DISABLED)


def main():
    root = tk.Tk()
    BasketballScoreboard(root)
    root.mainloop()


if __name__ == "__main__":
    main()
