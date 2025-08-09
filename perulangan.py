# membuat segitiga

sisi = 9

# menggunakan for
# dummy variable 
print("awal for")
count = 1
for i in range(sisi):
    print("*"*count)
    count += 1

print("akhir")
# mengunakan while
print("awal while")
count = 1
while True:
    print("*"*count)
    count += 1

    if count > sisi:
        break
print("akhir while")

# hanya ganjil saja
print("ganjil")
count = 1
spasi = int(sisi/2)

while True:
    if (count%2):

        print(" "*spasi,"+"*count)
        spasi -= 1
        count += 1
    else:

        count += 1
        continue

    if count > sisi:
        break

print("beres")
