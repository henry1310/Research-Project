
from scipy.optimize import brentq, minimize_scalar
from virtual_panel import VirtualPVPanel

panel = VirtualPVPanel()

resistance_values = [0.020, 0.010, 0.005, 0.001]

print("SERIES RESISTANCE SENSITIVITY")
print("-" * 90)
print(
    f"{'Rs_cell':<12}"
    f"{'Rs_panel':<12}"
    f"{'Voc (V)':<12}"
    f"{'Vmpp (V)':<12}"
    f"{'Pmpp (W)':<12}"
    f"{'FF (%)':<12}"
)

for rs in resistance_values:

    panel.Rs_cell = rs
    panel.Rs = rs * panel.Ns

    panel.change_weather(1000, 25)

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
    Pmpp = -result.fun
    Isc = panel.get_current(0)

    FF = Pmpp / (Voc * Isc) * 100

    print(
        f"{rs:<12.3f}"
        f"{panel.Rs:<12.3f}"
        f"{Voc:<12.4f}"
        f"{Vmpp:<12.4f}"
        f"{Pmpp:<12.4f}"
        f"{FF:<12.2f}"
    )
