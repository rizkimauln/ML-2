#%%
import pandas as pd
import matplotlib.pyplot as plt

#Membaca data
data = pd.read_csv("tips.csv")

#Menghitung jumlah masing-masing jenis kelamin (Male & Female) pada kolom 'sex'
gender_counts = data['sex'].value_counts()

# 3. Membuat visualisasi Pie Chart
plt.figure(figsize=(8, 6)) # Mengatur ukuran grafik

# Membuat pie chart
plt.pie(gender_counts, 
        labels=gender_counts.index, 
        autopct='%1.1f%%', 
        startangle=90, 
        colors=['#66b3ff', '#ff9999'])

plt.title("Persentase Pemberi Tip Berdasarkan Jenis Kelamin")
plt.axis('equal') 

# Menampilkan grafik
plt.show()
#%%