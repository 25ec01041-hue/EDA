import numpy as np
import matplotlib.pyplot as plt


Is = 1e-12
Vt = 0.026
arr = np.linspace(0, 0.8, 80)
Vd=arr.tolist()
n_values = [1, 1.5, 2]

for n in n_values:
    Id = Is*( np.exp(np.array(Vd) / (n * Vt)) - 1 )
    plt.plot(Vd, Id, label=f"n = {n}")

plt.title("Shockley Diode IV characteristic")
plt.xlabel(r'Voltage $Vd$ (V)', fontsize=12, labelpad=10)
plt.ylabel(r'Current $Id$ (mA)', fontsize=12, labelpad=10)
plt.legend(title="Ideality Factor", fontsize=10, loc='upper left')
plt.savefig("Diode_IV.png", dpi=350, bbox_inches='tight')
plt.grid(True , linestyle='--', alpha=0.6)
plt.show()