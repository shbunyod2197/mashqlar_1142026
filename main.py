# 1
a = int(input("Summa kirit: "))

if a > 0:
    if a < 50000:
        print("Chegirma yo'q")
    elif a < 100000:
        print("5% chegirma")
    elif a < 200000:
        print("10% chegirma")
    else:
        print("15% chegirma")
else:
    print("Bizda qarz berilmidi qarz olinadi!")
# 2
s = input("Svetofor rangi: ")

if s == "qizil":
    print("To'xta")
elif s == "sariq":
    print("Tayorlaning")
elif s == "yashil":
    print("Olg'a")
elif s == "":
    print("Bo'sh yo'l")
else:
    print("Kuting")
# 3
d = int(input("0-23 soatni kirit: "))

if 6 >= d > 11:
    print("Ertalbki dori ich")
elif 12 >= d >= 17:
    print("Kundizgi dori ich")
elif 18 >= d >= 23:
    print("Kechki dori ich")
elif 0 >= d >= 5:
    print("Nishatib yatibsan uxla")
# 4
h = int(input("Haroratni kirit: "))

if h < 0:
    print("Qalin kiyining")
elif h <= 15:
    print("Jaket kiyining")
elif h <= 25:
    print("Futbolka yetarli")
else:
    print("Yengil kiyim, soyabon oling")
# 5
f = int(input("Maktab sinf kirit: "))
ogir = float(input("Og'ir kirit: "))
if 1 <= f <= 4 and ogir > 2:
        print("Og'ir kamaytiring")
elif 5 >= f >= 9 and ogir > 4:
        print("Bo'ladi lekin kamaytiring")
else:
    print("Normal")
# 6
j = int(input("Yoshni kirit: "))
og = input("og'r yoki oddiy: ")

if 10 <= j <= 70:
    print("Zudlik bilan")
elif og == "og'ir":
    print("1-soat ichida")
elif og == "oddiy":
    print("odiiy")
else:
    print("3-soat kut")
# 7
kun = input("damo lish yoki ish: ")
masofa = float(input("km kirit: "))

if kun == "dam olish":
    km_narxi = 3600
else:
    km_narxi = 3000
umumiy_narx = km_narxi * masofa
print(f"Yakuniy to‘lov: {umumiy_narx:.0f} so‘m")
# 8
harorat = float(input("Haroratni kiriting (°C): "))
yomgir = int(input("Yomg'ir ehtimolini kiriting (%): "))

if yomgir >= 70:
    print("Uyda qoling")
elif harorat < 5:
    print("Juda sovuq, sayr qilish tavsiya etilmaydi")
else:
    print("Ajoyib kun, sayrga boring!")
# 9
daromad = float(input("Oylik daromadingizni kiriting: "))
xarajat = float(input("Oylik xarajatlaringizni kiriting: "))

if xarajat > daromad:
    print("Xavfli! Xarajatlarni kamaytiring")
elif xarajat == daromad:
    print("Aynan yetarli")
else:
    print("Ajoyib! Tejamkorlik qilyapsiz")
# 10
turi = input("Velosiped turini kiriting (shahar/sport): ").lower()
vaqt = int(input("Ijara vaqti (soat): "))

if turi == "shahar":
    soat_narxi = 10000
else:
    soat_narxi = 15000

umumiy_narx = soat_narxi * vaqt

if vaqt >= 5:
    umumiy_narx *= 0.8
elif vaqt >= 3:
    umumiy_narx *= 0.9

print(f"Yakuniy to'lov: {int(umumiy_narx)} so'm")
