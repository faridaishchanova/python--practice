# Function - ma'lum bir vazifani bajaradigan kod blokidir.
# Ularni qayta ishlatish mumkin, bu kodni takrorlashdan qochishga yordam beradi va dastur tuzilishini yaxshilaydi.
# print(), range(), input(), list(), type()
# declaration(funksiya elon qilish)
# def salom_ber():

#     """Salom beruvchi funksiya"""
#     print("Assalomu alaykum!")
#  call(funksiya chaqirish)
#     salom_ber()  # Funksiyani chaqirish
#     salom_ber()  # Funksiyani yana bir marta chaqirish

    # FUNKSIYAGA QIYMAT UZATISH
# parametrlar - funksiyaga qiymat uzatish uchun ishlatiladi
# argumentlar - funksiyani chaqirishda uzatiladigan qiymatlar
# def salom_ber(ism):
#     """Fodyalanuvchi ismini qabul qilib, unga salom beruvchi funksiya"""
#     print(f"Assalomu alaykum, hurmatli {ism.title()}!")

# salom_ber("Ali")  # Funksiyani ism bilan chaqirish
# salom_ber("Vali")  # Funksiyani yana bir ism bilan chaqirish

def yigindi(a, b):
 print(a + b)

 yigindi(5, 10)  # 15 ni chiqaradi
 yigindi(3, 7)  # 10

def yosh_hisobla(ism = "Olim", tugilgan_yil = "1987"):
 yosh = 2026 - tugilgan_yil
 print(f"{ism}ning yoshi: {yosh}")

 yosh_hisobla("Ismoil", 2000) #yoshi: 26
 yosh_hisobla("Gulbahor", 1995) # yoshi 31
 yosh_hisobla()
 yosh_hisobla("Jumagul", 1960)
 yosh_hisobla()

# def yosh_hisobla(tugilgan_yil, joriy_yil=2020):
#     """Foydalanuvchi tug'ilgan yilidan uning yoshini hisoblaydi"""
#     print(f"Siz {joriy_yil-tugilgan_yil} yoshdasiz")
    
# tyil = input("Tug'ilgan yilingizni kiriting: ")
# yosh_hisobla(tyil)
# def salom_ber():
#     """Salom beruvchi funksiya"""
#     print("Assalomu alaykum!")

# salom_ber('hasan')
def toliq_ism(ism, familiya):
    """Foydalanuvchi ism va familiyasini jamlab chiqaruvchi funksiya"""
    print(f"Foydalanuvchi ismi: {ism.title()}\n"
          f"Foydalanuvchi familiyasi: {familiya.title()}")
 
toliq_ism('olim', 'hakimov')