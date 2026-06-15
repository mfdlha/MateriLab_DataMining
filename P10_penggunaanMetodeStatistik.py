## Untuk melihat hasil Central Tendensi total pendapatan ke semua kota

import pandas as pd

# Membaca file data
data = pd.read_csv('supermarket_sales.csv')

# Menghapus baris dengan nilai kosong pada kolom 'gross income'
clean = data.dropna(subset=['gross income'])

# Menampilkan deskripsi statistik dari kolom 'gross income'
gross_income_description = clean['gross income'].describe()

# Menampilkan hasil
print(gross_income_description)



## Untuk melihat hasil central tendensi dari nilai Pendapatan dari semua kota

import pandas as pd

# Membaca file data
data = pd.read_csv('supermarket_sales.csv')

# Menghapus baris dengan nilai kosong pada kolom 'Pendapatan'
clean = data.dropna(subset=['gross income'])

# Menghitung rata-rata pendapatan per kota
mean_pendapatan = clean.groupby('City')['gross income'].mean()

# Menghitung median pendapatan per kota
median_pendapatan = clean.groupby('City')['gross income'].median()

# Menghitung standar deviasi pendapatan per kota
std_dev_pendapatan = clean.groupby('City')['gross income'].std()

# Menampilkan hasil
for kota in mean_pendapatan.index:
    print(f'City: {kota}')
    print(f'Rata-rata gross income: {mean_pendapatan[kota]:.2f}')
    print(f'Median gross income: {median_pendapatan[kota]:.2f}')
    print(f'Standar Deviasi gross income: {std_dev_pendapatan[kota]:.2f}')
    print()
