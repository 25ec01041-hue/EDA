import csv
import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt

df=pd.read_csv("C:\\Users\\kushw\\AppData\\Local\\Temp\\3453ada6-9ba1-46d2-a837-7bb437fc644e_Electrical Data.zip.Electrical Data.zip\\Electrical Data\\MOSFET_ID_VGS.csv")

fig,ax = plt.subplots(1, 2, figsize=(11,4.2))
for v_ds, g in df.groupby('V_DS (V)'):
    g=g.sort_values('V_GS (V)')
    gm=np.gradient(g['I_D (mA)'], g['V_GS (V)'])

    ax[0].plot(g['V_GS (V)'], g['I_D (mA)'], marker='o', linewidth=2, label=f'$V_{{DS}}$ = {v_ds} V')
    ax[1].plot(g['V_GS (V)'], gm, marker='o', linewidth=2, label=f'$V_{{DS}}$ = {v_ds} V')

ax[0].set_title('MOSFET Transfer Characteristics ($I_D$ vs $V_{GS}$)', fontsize=14, fontweight='bold', pad=15)
ax[0].set_xlabel('$V_{GS}$ (V)'); ax[0].set_ylabel('$I_D$ (mA)')
ax[1].set_title('Transconductance ($g_m = dI_D/dV_{GS}$)', fontsize=14, fontweight='bold', pad=15)
ax[1].set_xlabel('$V_{GS}$ (V)'); ax[1].set_ylabel('$g_m$ (mS)')

for a in ax:
    a.grid(True, linestyle='--', alpha=0.6)
    a.legend(fontsize=9)
plt.tight_layout()
plt.savefig('gm_trnasfer.png', dpi=300)
plt.show()