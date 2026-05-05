import random

angka_rahasia = random.randint(1, 10)
tebakan = int(input("Tebak angka (1-10): "))

if tebakan == angka_rahasia:
    print("Tebakan benar!")
else:
    print("Salah, angka yang benar adalah", angka_rahasia)