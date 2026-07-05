import pandas as pd
import matplotlib. pyplot as plt

df = pd.read_csv('AEP_hourly.csv')

#عرض اول 5 سطور في التيرمنال عشان نتاكد من القراءه

print("---first 5 lines in the data energy----")
print(df.head())
print("=="*50)

#طباعة اعلى حمل كخرباىي تم تسجيله
#بافتراض انه العمود الكهرباةي الثاني يحتوي على الميجا واط

MW_column = df .columns[1]
max_load = df[MW_column].max()
print("the peak load in the time")
print("=="*50)

df_head = df.head(500)
plt.figure(figsize=(10, 5))
plt.plot(df_head[df.columns[0]], df_head[MW_column] , color='green' ,linewidth=1.5)

plt.title('Electrical Load Profile (First 500 Hours)')
plt.xlabel('Timestamp / Date Time')
plt.ylabel('Power(MW)')
plt.grid(True)
plt.show()

