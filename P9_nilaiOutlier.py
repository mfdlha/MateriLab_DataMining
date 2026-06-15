## Untuk mengetahui nilai outlier pada variabel Total

import pandas as pd

# Membaca file data
data = pd.read_csv('supermarket_sales.csv')

# Membersihkan data dari missing values
clean = data.dropna()

# Mengubah tipe data kolom 'Total' menjadi numerik
clean['Total'] = pd.to_numeric(clean['Total'], errors='coerce')

# Menghitung quartile 1, quartile 3, dan IQR
q1 = clean['Total'].quantile(0.25)
q3 = clean['Total'].quantile(0.75)
iqr = q3 - q1

# Menghitung batas atas dan batas bawah
upbound = q3 + 1.5 * iqr
lowbound = q1 - 1.5 * iqr

print(f'Upper Boundary: {upbound:.2f}' )
print(f'Lower Boundary: {lowbound:.2f}')

# Menghitung persentase outlier
outliers = clean[(clean['Total'] < lowbound) | (clean['Total'] > upbound)]
percentage_of_outliers = len(outliers) * 100 / len(clean['Total'])
print(f'Percentage of outliers: {percentage_of_outliers:.2f}%')

# Menyimpan menjadi data set baru setelah penghapusan outluer
# df_iqr_removed = remove_outlier-iqr(df, non_categorical_columns)
# df_iqr_removed.to_csv('supermarket_sales_without_outlier.csv', index=False)
