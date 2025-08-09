# kumpullan data
data_angka = [1,23,4,5,5]
print(data_angka)

# data string
data_string = ["dimas","dim","tra"]
print(data_string)

#boolean
data_boolean = [True,False,True,False]
print(data_boolean)

#campuran 
data_campuran = [2,"bal-bala",2,"cireneg"]
print(data_campuran)

#list
data_range = range(0,30,5)
print(data_range)
data_list = list(data_range)
print(data_list)

# list dengan dor loop
list_pake_for = [i**2 for i in range(0,10)]
print(list_pake_for)

# membuat list pake for pake if
list_pake_for_if = [i for i in range(0,10) if i != 4]
print(list_pake_for_if)

#genap
list_pake_for_if = [i for i in range(0,10) if i%2 == 0]
print(list_pake_for_if)

# ganjil 
list_pake_for_if = [i**3 for i in range(0,10) if i%2 != 0]
print(list_pake_for_if)