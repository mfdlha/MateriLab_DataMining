##Untuk mengetahu nilai skewness antara variabel quantity,gross income dan total

import pandas as pd

# Membaca file data
data = pd.read_csv('supermarket_sales.csv')

# Membersihkan data dari missing values
clean = data.dropna()

# Mengubah tipe data kolom 'Quantity', 'gross income', dan 'Total' menjadi numerik
clean['Quantity'] = pd.to_numeric(clean['Quantity'], errors='coerce')
clean['gross income'] = pd.to_numeric(clean['gross income'], errors='coerce')
clean['Total'] = pd.to_numeric(clean['Total'], errors='coerce')

# Menghitung kemiringan (skewness) dari variabel 'Quantity', 'gross income', dan 'Total'
skewness = clean[['Quantity', 'gross income', 'Total']].skew()

# Menampilkan hasil kemiringan
print(skewness)
