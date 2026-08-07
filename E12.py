import numpy as np
import matplotlib.pyplot as plt
import math

# MOSFET Parameters (from the lab sheet)
Vth = 2*(0.026)* 13.41 + 6*(0.026)         # Threshold Voltage (V)
mu = 400e-4        # Mobility (m^2/V.s)
Cox = 1e-10/1e-8        # Oxide capacitance (F/m^2)
W = 4e-6           # Width (m)
L = 0.18e-6        # Length (m)
g = math.sqrt((2*1.6*1e-19*1e-12*1e16))/Cox
a = 1+g/2*(math.sqrt(0.026*13.41))
# Constant
k = mu * Cox * (W / L)

# Gate voltages
VGS_values = [1,2,3]

# Drain voltage sweep
VDS = np.linspace(0, 4, 100)

plt.figure(figsize=(8,6))

for VGS in VGS_values:
    ID = []

    for V in VDS:

        if VGS <= Vth:
            current = 0

        elif V < (VGS - Vth):
            # Triode region
            current = k * ((VGS - Vth) * V - (V**2) / 2)

        else:
            # Saturation region
            current = 0.5 * k * (VGS - Vth)**2

        ID.append(current * 1000)   # Convert A to mA

    plt.plot(VDS, ID, linewidth=2, label=f"VGS = {VGS} V")

plt.title("MOSFET ID-VDS Characteristics (SPICE 1)")
plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("MOSFET_SPICE1.png", dpi=350)
plt.show()


for VGS in VGS_values:
    ID = []

    for V in VDS:

        if VGS <= Vth:
            current = 0

        elif V < (VGS - Vth):
            # Triode region
            current = k * ((VGS - Vth) * V - a*(V**2) / 2)

        else:
            # Saturation region
            current = 0.5 * k * (VGS - Vth)**2

        ID.append(current * 1000)   # Convert A to mA

    plt.plot(VDS, ID, linewidth=2, label=f"VGS = {VGS} V")

plt.title("MOSFET ID-VDS Characteristics (SPICE3)")
plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("MOSFET_SPICE3.png", dpi=350)
plt.show()

