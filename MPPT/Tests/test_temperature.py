import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from virtual_panel import VirtualPVPanel

from scipy.optimize import brentq, minimize_scalar
from virtual_panel import VirtualPVPanel

panel = VirtualPVPanel()

temperatures = [25, 45, 65]

print("TEMPERATURE VALIDATION")
print("-" * 85)
print(
    f"{'Temp (C)':<12}"
    f"{'Isc (A)':<12}"
    f"{'Voc (V)':<12}"
    f"{'Vmpp (V)':<12}"
    f"{'Impp (A)':<12}"
    f"{'Pmpp (W)':<12}"
)

for temp in temperatures:

    panel.change_weather(irradiance=1000, temp=temp)

    Isc = panel.get_current(0)

    Voc = brentq(
        lambda V: panel._implicit_equation(0, V),
        0.0,
        60.0
    )

    result = minimize_scalar(
        lambda V: -panel.get_power(V),
        bounds=(0, Voc),
        method="bounded"
    )

    Vmpp = result.x
    Impp = panel.get_current(Vmpp)
    Pmpp = -result.fun

    print(
        f"{temp:<12.0f}"
        f"{Isc:<12.4f}"
        f"{Voc:<12.4f}"
        f"{Vmpp:<12.4f}"
        f"{Impp:<12.4f}"
        f"{Pmpp:<12.4f}"
    )
