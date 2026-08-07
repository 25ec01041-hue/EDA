import sys
import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np
df = pd.read_csv("C:\\Users\\kushw\\AppData\\Local\\Temp\\a225cde0-8168-4e3a-956f-65b42cb80c20_Electrical Data.zip.Electrical Data.zip\\Electrical Data\\MOSFET_ID_VDS.csv")


plt.figure(2, figsize=(10, 6)) # a SECOND, separate window
for v_gs, group in df.groupby('V_GS (V)'):
    v_ds = group['V_DS (V)']
    i_d = group['I_D (mA)']
    did_dvds = np.gradient(i_d, v_ds) # mA / V = mS
    plt.plot(v_ds, did_dvds, marker='s', linestyle='--', linewidth=2,
        label=f'$V_{{GS}}$ = {v_gs} V')

plt.title('Differential Output Conductance $g_d = dI_D/dV_{DS}$',
    fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Conductance, $g_d$ (mS)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', loc='upper right', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.savefig(" Id_Vds.png", dpi=300, bbox_inches='tight')
plt.tight_layout()
plt.show()
