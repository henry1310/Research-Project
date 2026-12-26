import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from virtual_panel import VirtualPVPanel

panel = VirtualPVPanel()

conditions = [[1000,25],
              [600, 25],
              [300,25],
              [1000,65],
              [600,65],
              [300,65]] #Irradiance, temperature

print("G (W/m²) | Temp (°C) | Isc (A) | Voc (V) | Vmpp (V) | Impp (A) | Pmpp (W)")

for irradiance, temperature in conditions:
    panel.change_weather(irradiance, temperature)

    Isc = panel.get_current(0)

    # Open-circuit voltage: find voltage where current becomes zero
    from scipy.optimize import brentq

    Voc = brentq(
        lambda v: panel._implicit_equation(0.0,v),
        0,
        60
    )

    Vmpp, Impp, Pmpp = panel.get_mpp(v_max=Voc, num_points=10000)

    print(
        f"{irradiance:8} | {temperature:9} | "
        f"{Isc:7.4f} | {Voc:7.4f} | "
        f"{Vmpp:8.4f} | {Impp:8.4f} | {Pmpp:8.4f}"
    )