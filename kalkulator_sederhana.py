print(19*"=")
print("kalkulator sederhana")
print(19*"=" + "\n")

angka_1 = float(input("masukan angka 1 = "))
operator = input("operator (+,-,x,/) :")
angka_2 = float(input("masukan angka 2 = "))

# percabangnya
if operator == "+":
    hasil = angka_1 + angka_2
    print(f"hasilnya adalah {hasil}")
elif operator == "-":
    hasil = angka_1 - angka_2
    print(f"hasilnya adalah {hasil}")
elif operator == "/":
    hasil = angka_1 / angka_2
    print(f"hasilny adalah {hasil}")
elif operator == "X" or operator == "*":
    hasil = angka_1 * angka_2
    print(f"hasilnya adalah {hasil}")
else:
    print(f"yang bener ddongg woy!")

print(f"selesai woyy!")