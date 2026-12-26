import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from virtual_panel import VirtualPVPanel
from scipy.optimize import brentq, minimize_scalar

panel = VirtualPVPanel()

conditions = [
    (1000, 25),
    (600, 25),
    (300, 25),
    (1000, 65),
    (600, 65),
    (300, 65)
]

for irradiance, temperature in conditions:
    panel.change_weather(irradiance, temperature)

    Voc = brentq(
        lambda v: panel._implicit_equation(0.0, v),
        0,
        60
    )

    result = minimize_scalar(
        lambda v: -panel.get_power(v),
        bounds=(0, Voc),
        method="bounded"
    )

    Vmpp = result.x
    Pmpp = -result.fun
    Impp = panel.get_current(Vmpp)

    print(f"\nG = {irradiance} W/m², T = {temperature} °C")
    print(f"Voc  = {Voc:.6f} V")
    print(f"Vmpp = {Vmpp:.6f} V")
    print(f"Impp = {Impp:.6f} A")
    print(f"Pmpp = {Pmpp:.6f} W")