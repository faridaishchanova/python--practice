# Amaliyot
#  1.
python_dict = {
  'bellon': "mantiqiy qiymat",
  'float': "o'nlik son",
  'int': "butun son",
  'string': "matn" ,
  'if': "shart operatori",
  'list': "ro'yxat",
  ' tuple': "o'zgarmas ro'yxat",
  'dict': "lug'at",
  'for': "takrorlash operatori",
  'else': "aks holda operatori",
}
print("Python Izohli Lug'ati (Alifbo tartibida):\n")
# sorted() funksiyasi kalitlarni alifbo bo'yicha tartiblaydi
for key, value in sorted(python_dict.items()):
    print(f"{key.title()} - {value.title()}")
# 2.
davlatlar_poytaxtlar = {
    "AQSH": "Washington D.C.",
    "ITALIYA": "Rim",
    "MALAYZIYA": "Kuala-Lumpur",
    "O'ZBEKISTON": "Toshkent",
    "QIRG'IZISTON": "Bishkek",
    "QOZOG'ISTON": "Astona",
    "ROSSIYA": "Moskva",
    "SINGAPUR": "Singapur",
    "TOJIKISTON": "Dushanbe"
}
print("Dunyo davlatlari:")
for davlat in sorted(davlatlar_poytaxtlar.keys()):
    print(davlat)

print("Dunyo poytaxtlari:")
for poytaxt in sorted(davlatlar_poytaxtlar.values()):
    print(poytaxt)
davlat = input("Davlat nomini kiriting: ").lower()

if davlatlar_poytaxtlar.get(davlat) == None:
    print("Kechirasiz, bizda bu haqida ma'lumot yo'q")
else:

    print(f"{davlat.title()}ning poytaxti {davlatlar_poytaxtlar[davlat].title()} shahri")
 