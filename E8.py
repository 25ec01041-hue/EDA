import csv
import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt

df=pd.read_csv("C:\\Users\\kushw\\AppData\\Local\\Temp\\a225cde0-8168-4e3a-956f-65b42cb80c20_Electrical Data.zip.Electrical Data.zip\\Electrical Data\\MOSFET_ID_VDS.csv")
print(df.columns)
print(df.shape)

for v_gs, group in df.groupby('V_GS (V)'):
    v_ds = group["V_DS (V)"]
    i_d = group["I_D (mA)"] 
    did_dvds = np.gradient(i_d,v_ds)
    plt.plot(v_ds, did_dvds, marker="o", linewidth=2, label=f"$V_{{GS}}$ = {v_gs} V")

plt.title("Differential Output Conductance ($g_d = dI_D/dV_{DS}$ vs $V_{DS}$)", fontsize=14, fontweight="bold", pad=15)
plt.xlabel("Drain-to-Source Voltage, $V_{DS}$ (V)", fontsize=12, labelpad=10)
plt.ylabel("Conductance, $g_d$ (mS)", fontsize=12, labelpad=10)
plt.legend(title="Gate-Source Voltage", title_fontsize="11", loc="upper left", fontsize="10")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("gd_vds.png", dpi=300)
plt.show()