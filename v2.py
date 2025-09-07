import time
import datetime
import os
import winsound
import string

# Hacker typer effect
def hacker_print(text, delay=0.02):
    """Gradually print the text"""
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

# Simple countdown timer
def simple_timer():
    seconds = int(input("⏰ Enter seconds for the timer: "))

    while seconds:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        sec = seconds % 60
        remaining = f"{hours:02d}:{minutes:02d}:{sec:02d}"
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"\n⏳ Time left: {remaining}")
        time.sleep(1)
        seconds -= 1

    print("🚨 ALARM! Time is up!")
    winsound.Beep(1000, 1000)

# Timer + typer
def timer_and_typer():
    target_time = input("⏰ Enter target time (HH:MM): ")
    word = input("📝 Enter the target word: ")

    print(f"Timer set for {target_time}. Waiting...")
    while True:
        now = datetime.datetime.now().strftime("%H:%M")
        if now == target_time:
            print("\n🚨 ALARM! Time reached!\n")
            # Alarm sound 3 times
            for _ in range(3):
                winsound.Beep(1200, 500)
                time.sleep(0.5)
            # Print target word 2 times with hacker typer effect
            for _ in range(2):
                hacker_print(word)
                print()
                time.sleep(0.3)
            break
        time.sleep(1)

# Menu
def menu():
    while True:
        print("\n📌 MENU:")
        print("1 - Simple timer")
        print("2 - Timer and typer")
        print("0 - Exit")

        choice = input("Choose (1/2/0): ")

        if choice == "1":
            simple_timer()
        elif choice == "2":
            timer_and_typer()
        elif choice == "0":
            print("Exited 👋")
            break
        else:
            print("❌ Invalid choice!")

# Run the program
menu()
