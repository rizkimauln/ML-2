#%%
import pandas as pd
import matplotlib.pyplot as plt

# Baca data
data_makanan = pd.read_csv("Food and Calories - Sheet1.csv")

# Bersihkan teks ' cal' dan ubah ke integer
data_makanan['Kalori_Angka'] = data_makanan['Calories'].str.replace(' cal', '', case=False).astype(int)

# Ambil 10 kalori tertinggi
top_10_makanan = data_makanan.sort_values(by='Kalori_Angka', ascending=False).head(10)

# Visualisasi Bar Chart
plt.figure(figsize=(10, 6))
plt.barh(top_10_makanan['Food'], top_10_makanan['Kalori_Angka'], color='#ff7f50')
plt.gca().invert_yaxis() # Urutkan dari terbesar di atas

# Judul dan Label
plt.title("Top 10 Makanan dengan Kalori Tertinggi")
plt.xlabel("Jumlah Kalori (cal)")
plt.ylabel("Nama Makanan")

# Tambahkan label angka di ujung bar
for index, value in enumerate(top_10_makanan['Kalori_Angka']):
    plt.text(value + 15, index, f"{value} cal", va='center')

plt.tight_layout()
plt.show()
#%%