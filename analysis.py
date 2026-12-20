import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('charity_data.csv')
print(df.groupby('Area')['People_Helped'].sum())
print(df.groupby('Help_Type')['Amount'].sum())
df.groupby('Area')['People_Helped'].sum().plot(kind='bar')
plt.title('People Helped Area Wise')
plt.show()
