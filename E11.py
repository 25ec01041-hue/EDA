import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:\\Users\\kushw\\AppData\\Local\\Temp\\1c85f828-a916-4969-ba54-7e694304e210_Electrical Data.zip.Electrical Data.zip\\Electrical Data\\Diode_IV_Temperature.csv")

for t, group in df.groupby('T (C)'):
    plt.plot(group['V (V)'], group['I (mA)'], marker='o', linewidth=2, label=f'Temperature = {t} °C')
plt.title('Diode I-V Characteristics', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Voltage (V)', fontsize=12, labelpad=10)
plt.ylabel('Current (mA)', fontsize=12, labelpad=10)
plt.legend(title='Temperature', title_fontsize='11', loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)   
plt.tight_layout()
plt.savefig('diode_iv.png', dpi=350)
plt.show()
