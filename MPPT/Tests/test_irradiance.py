
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from virtual_panel import VirtualPVPanel

panel = VirtualPVPanel()

irradiance_levels = [1000, 600, 300]

print("IRRADIANCE VALIDATION")
print("-" * 75)
print(f"{'G (W/m2)':<15}{'Isc (A)':<15}{'Voc (V)':<15}{'Vmpp (V)':<15}{'Pmpp (W)':<15}")

for G in irradiance_levels:

    panel.change_weather(irradiance=G, temp=25)

    # Short-circuit current
    Isc = panel.get_current(0)

    # Open-circuit voltage
    Voc = brentq(
        lambda V: panel._implicit_equation(0, V),
        0.0,
        60.0
    )

    # Find maximum power point
    result = minimize_scalar(
        lambda V: -panel.get_power(V),
        bounds=(0, Voc),
        method="bounded"
    )

    Vmpp = result.x
    Pmpp = -result.fun

    print(
        f"{G:<15.0f}"
        f"{Isc:<15.4f}"
        f"{Voc:<15.4f}"
        f"{Vmpp:<15.4f}"
        f"{Pmpp:<15.4f}"
    )
