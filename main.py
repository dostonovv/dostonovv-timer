import time
import datetime
import os
import winsound
import string

# Hacker typer effekti
def hacker_print(text, delay=0.02):
    """Matnni bosqichma-bosqich chiqarish"""
    temp = ''
    for ch in text:
        for i in string.printable:
            if i == ch:
                time.sleep(delay)
                print(temp + i)
                temp += ch
                break
            else:
                time.sleep(delay)
                print(temp + i)

# Oddiy countdown timer
def simple_timer():
    sekundlar = int(input("⏰ Necha sekundga timer qo‘yilsin? "))

    while sekundlar:
        soat = sekundlar // 3600
        minut = (sekundlar % 3600) // 60
        sec = sekundlar % 60
        vaqt_qolgan = f"{soat:02d}:{minut:02d}:{sec:02d}"
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"\n⏳ Qolgan vaqt: {vaqt_qolgan}")
        time.sleep(1)
        sekundlar -= 1

    print("🚨 SIGNAL! Vaqt tugadi!")
    winsound.Beep(1000, 1000)

# Timer + typer
def timer_and_typer():
    soat = input("⏰ Timer soatini kiriting (HH:MM formatda): ")
    soz = input("📝 Target so‘zni kiriting: ")

    print(f"Timer {soat} ga o‘rnatildi. Kutilyapti...")
    while True:
        hozir = datetime.datetime.now().strftime("%H:%M")
        if hozir == soat:
            print("\n🚨 SIGNAL! Vaqt keldi!\n")
            # Signal 3 marta chalsin
            for _ in range(3):
                winsound.Beep(1200, 500)
                time.sleep(0.5)
            # Target so‘z 10 marta hacker typer bilan chiqsin
            for _ in range(10):
                hacker_print(soz)
                print()  # bo‘sh qatordan keyin keyingisi
                time.sleep(0.3)
            break
        time.sleep(1)

# Menu
def menu():
    while True:
        print("\n📌 MENYU:")
        print("1 - Simple timer")
        print("2 - Timer and typer")
        print("0 - Exit")

        tanlov = input("Tanlang (1/2/0): ")

        if tanlov == "1":
            simple_timer()
        elif tanlov == "2":
            timer_and_typer()
        elif tanlov == "0":
            print("Chiqildi 👋")
            break
        else:
            print("❌ Noto‘g‘ri tanlov!")

# Dasturni ishga tushirish
menu()
