# TableroBaloncesto

Marcador de baloncesto de escritorio hecho con Python y tkinter: puntos por equipo, reloj del periodo (10 minutos), reloj de tiro (24 segundos), dirección del ataque y 4 periodos.

## Ejecutar

Solo necesita Python 3 (tkinter viene incluido en Windows y macOS; en Linux instala `python3-tk`).

```bash
python TableroBaloncesto.py
```

## Controles

- **A +1 / A -1 / B +1 / B -1**: suman o restan puntos.
- **Iniciar / Pausa / Reanudar Tiempo**: controla el reloj del periodo y el de tiro.
- **Cambiar Dirección**: cambia la posesión y reinicia el reloj de tiro.
- **Reiniciar tiro (24)**: reinicia el reloj de tiro.

Al llegar a 00:00 pasa al siguiente periodo; después del cuarto, el partido termina.

## Ideas para la fábrica

Este tablero es buen candidato para la parte de IoT: mostrarlo en una pantalla con Raspberry Pi y controlarlo con botones físicos.
