## Melakukan perhitungan untuk Uji Chi-Square
import pandas as pd
from scipy import stats

#Membaca data dari file CSV
data = pd.read_csv('supermarket_sales.csv')

#Mengambil sampel pembelian produk konsumen perempuan dan laki-laki
perempuan = data[data['Gender'] == 'Female']['Quantity']
lakilaki = data[data['Gender'] == 'Male']['Quantity']

#Melakukan uji Two-Sample Independent t-test
statistic, p_val = stats.ttest_ind(perempuan, lakilaki, equal_var=False)
print('P-value:', p_val)

#Menentukan tingkat signifikansi
alpha = 0.05

#Mengevaluasi hipotesis
if p_val < alpha:
    print('Tolak H0')
else:
    print('Terima H0')
