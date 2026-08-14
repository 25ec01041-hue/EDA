import numpy as np
import matplotlib.pyplot as plt


Is = 1e-12
Vt = 0.02585
arr = np.linspace(0, 0.8, 80)
Vd=arr.tolist()
n_values = [1, 1.5, 2]

for n in n_values:
    Id = Is*( np.exp(np.array(Vd) / (n * Vt)) - 1 )
    plt.plot(Vd, Id, label=f"n = {n}")
    Data_n = {'Vd': Vd, 'Id': Id}
    print(f"Data for n ={Data_n}:")
    

plt.title("Shockley Diode IV characteristic")
plt.xlabel(r'Voltage $Vd$ (V)', fontsize=12, labelpad=10)
plt.ylabel(r'Current $Id$ ', fontsize=12, labelpad=10)
# plt.yscale('log')
plt.legend(title="Ideality Factor", fontsize=10, loc='upper left')
plt.savefig("ShockleyDiodeIV.png", dpi=350, bbox_inches='tight')
plt.grid(True , linestyle='--', alpha=0.6)
plt.show()



for n in n_values:
    Id = Is*( np.exp(np.array(Vd) / (n * Vt)) - 1 )
    dId_dVd = np.gradient(Id, Vd)
    plt.plot(Vd,dId_dVd, label=f"n = {n}")

plt.title("Small signal conductance of Shockley Diode")
plt.xlabel(r'Voltage $Vd$ (V)', fontsize=12, labelpad=10)
plt.ylabel(r'Conductance $g_d$ ', fontsize=12, labelpad=10)
plt.yscale('log')
plt.legend(title="Ideality Factor", fontsize=10, loc='upper left')
plt.savefig("Shockley_DiodeConductancelog.png", dpi=350, bbox_inches='tight')
plt.grid(True , linestyle='--', alpha=0.6)
plt.show()