print("NAMA  : Ahmad Arifandi")
print("NIM   : F1E125009")
print("========= PROGRAM ALARM PONSEL =========")
import time
import datetime
import os

def alarm(waktu_setel):
    print(f"Alarm diset untuk {waktu_setel.strftime('%H:%M:%S')}")
    while True:
        waktu_sekarang = datetime.datetime.now().strftime("%H:%M:%S")
        if waktu_sekarang == waktu_setel.strftime("%H:%M:%S"):
            print(" Alarm berbunyi!")
            if nada_dering:
                try:
                    import winsound
                    for i in range(5):
                        winsound.Beep(1000, 500)
                except:
                    os.system("start alarm.mp3")
            else:
                print("Alarm hanya notifikasi tanpa suara.")
            break
        time.sleep(1)

print(" --- Input Setelan Alarm dari pengguna ---")

# fungsi bantu untuk validasi input angka
def input_angka(pesan, batas_min, batas_max):
    while True:
        teks = input(pesan).strip()
        if teks.isdigit():
            angka = int(teks)
            if batas_min <= angka <= batas_max:
                return angka
            else:
                print(f"Masukkan angka antara {batas_min}-{batas_max}.")
        else:
            print("Input tidak valid, silakan masukkan angka.")

jam = input_angka("Masukkan jam alarm (0-23): ", 0, 23)
menit = input_angka("Masukkan menit alarm (0-59): ", 0, 59)
detik = input_angka("Masukkan detik alarm (0-59): ", 0, 59)

pilihan_bunyi = input("Aktifkan nada dering (y) atau tidak (n)? (y/n): ").lower()
nada_dering = True if pilihan_bunyi == "y" else False

pilihan_stop = input("Apakah ingin menghentikan alarm sebelum berbunyi? (y/n): ").lower()
if pilihan_stop == "y":
    print("Alarm dibatalkan sebelum berbunyi.")
else:
    waktu_alarm = datetime.datetime.now().replace(hour=jam, minute=menit, second=detik, microsecond=0)
    alarm(waktu_alarm)