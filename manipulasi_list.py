# index  0        1      2
data = ["dimas","ratna","anaku","sobat","auah"]

# ngambiL Data
data_0 = data[0]
print(f"data pertama (index 0) = {data_0}")

data_terakhir = data[2]
print(f"data terakhir adalah = {data_terakhir}")

data_dimas =data[-3]
print(f"data dimas = {data_dimas}")

# mengambil jumlah data dalam list
panjang_data = len(data)
print(f"panjang data = {panjang_data}")

# menambahkan item pada list sesaui posisi
print(f"sebelum di tambah = \n{data}")

data.insert(1,"mamah")
print(f"data sesudah di tambah = \n{data}")

# menambahkan di akhuir\
data.append("jajang")
print(f"data di tambah lagi = \n{data}")

# menambah list dengan list
data_baru = ["deva","mita"]
data.extend(data_baru)
print(f"data gabungan = \n{data}")

# mengubah data
data[4] = "alex"
print(f"data rubah = \n{data}")

# meremove
data.remove("mamah")
print(f"data delete = \n{data}")

# delete data paling akhir
data_akhir = data.pop
print(f"data akhir = \n{data}")

print(data_akhir)
