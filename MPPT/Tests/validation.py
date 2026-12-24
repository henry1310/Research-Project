
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq, minimize_scalar

from virtual_panel import VirtualPVPanel


panel = VirtualPVPanel()

# Baseline environmental conditions
panel.change_weather(irradiance=1000, temp=25)

# Calculate open-circuit voltage
Voc = brentq(
    lambda V: panel._implicit_equation(0.0, V),
    0.0,
    60.0
)

# Calculate maximum power point with numerical optimization
result = minimize_scalar(
    lambda V: -panel.get_power(V),
    bounds=(0.0, Voc),
    method="bounded"
)

V_mpp = result.x
I_mpp = panel.get_current(V_mpp)
P_mpp = -result.fun

# Generate characteristic curves
V, I, P = panel.sweep_iv_curve(
    v_max=Voc,
    num_points=1000
)

# Print results
print("\n--- PV MODEL VALIDATION ---")
print(f"Temperature: {panel.temperature} C")
print(f"Irradiance: {panel.irradiance} W/m2")
print(f"Short-circuit current: {panel.get_current(0):.4f} A")
print(f"Open-circuit voltage: {Voc:.4f} V")
print(f"MPP voltage: {V_mpp:.4f} V")
print(f"MPP current: {I_mpp:.4f} A")
print(f"Maximum power: {P_mpp:.4f} W")

# Plot I-V curve
plt.figure(figsize=(8, 5))
plt.plot(V, I)
plt.scatter([V_mpp], [I_mpp], label="MPP")
plt.xlabel("Voltage (V)")
plt.ylabel("Current (A)")
plt.title("PV Panel I-V Characteristic")
plt.grid()
plt.legend()
plt.show()

# Plot P-V curve
plt.figure(figsize=(8, 5))
plt.plot(V, P)
plt.scatter([V_mpp], [P_mpp], label="MPP")
plt.xlabel("Voltage (V)")
plt.ylabel("Power (W)")
plt.title("PV Panel P-V Characteristic")
plt.grid()
plt.legend()
plt.show()
