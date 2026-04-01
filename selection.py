import pandas as pd

# 1. Membaca data
df = pd.read_csv("data_bencana.csv")

# 2. Normalisasi nama bencana dan pembersihan data (mengisi NaN dengan 0 untuk kolom numerik)
df['Jenis Bencana'] = df['Jenis Bencana'].replace({'Longsor': 'Tanah Longsor','Cuaca ekstrem': 'Cuaca Ekstrem'})

impact_columns = [
    'Meninggal', 'Luka / Sakit', 'Mengungsi', 
    'Rumah Rusak Berat', 'Rumah Rusak Sedang', 'Rumah Rusak Ringan', 'Rumah Terendam'
]
df[impact_columns] = df[impact_columns].fillna(0)

# 3. Filter tipe bencana yang ditargetkan
core_types = ['Banjir', 'Tanah Longsor', 'Cuaca Ekstrem']
df_filtered = df[df['Jenis Bencana'].isin(core_types)]

# 4. Agregasi Frekuensi (Pivot)
df_freq = df_filtered.pivot_table(index=['Kabupaten', 'Tahun', 'Bulan'], columns='Jenis Bencana', values='id', aggfunc='count', fill_value=0).reset_index()

# Pastikan semua kolom target ada
for col in core_types:
    if col not in df_freq.columns:
        df_freq[col] = 0

# 5. Agregasi Dampak (Sum)
df_impact = df_filtered.groupby(['Kabupaten', 'Tahun', 'Bulan'])[impact_columns].sum().reset_index()

# 6. Menggabungkan Frekuensi dan Dampak
df_final = pd.merge(df_freq, df_impact, on=['Kabupaten', 'Tahun', 'Bulan'])

# 7. Menambahkan Kolom Total
df_final['Total Kejadian'] = df_final[core_types].sum(axis=1)
df_final['Total Meninggal'] = df_final['Meninggal']
df_final['Total Rumah Rusak'] = df_final[['Rumah Rusak Berat', 'Rumah Rusak Sedang', 'Rumah Rusak Ringan']].sum(axis=1)

# 8. Simpan hasil agregasi
df_final.to_csv("data/data_bencana_agg.csv", index=False)

# Tampilkan hasil
print("Hasil Agregasi Lengkap (Frekuensi + Dampak):")
print(df_final.head())
