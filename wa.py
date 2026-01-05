# -*- coding: utf-8 -*-
import pywhatkit as kit
import csv
import time

# Path ke gambar-gambar yang akan dikirim
gambar1 = 'Gambar1.jpeg'
gambar2 = 'Gambar2.jpeg'

# Pesan yang akan dikirim setelah gambar
pesan = """HOST mengundang Anda untuk bergabung ke rapat Zoom yang terjadwal.

Topik: Forum Diskusi Publik "Penguatan Ideologi Pancasila, Demokrasi dan Hak Asasi Manusia"
Waktu: 18 Jul 2025 02:30 PM Jakarta

📌 Bergabung ke Rapat Zoom
https://telkomsel.zoom.us/j/98731356123?pwd=bBUbe4DWJggC0ayFNLFIZObtUjHgae.1

📊 Lihat wawasan rapat dengan Zoom AI Companion
https://telkomsel.zoom.us/launch/edl?muid=d3b2a352-700c-44d7-b7fb-29bf74cc954c

🆔 ID Rapat: 987 3135 6123
🔑 Kode Sandi: 147693

* Silahkan Save no ini untuk membuka link atau masuk zoom menggunakan ID dan PASSWORD
"""

with open('list_nomor.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        nomor = row['nomor']

        try:
            print(f"Mengirim gambar 1 ke {nomor}")
            kit.sendwhats_image(receiver=nomor, img_path=gambar1, caption="", wait_time=10, tab_close=True)
            time.sleep(15)

            print(f"Mengirim gambar 2 ke {nomor}")
            kit.sendwhats_image(receiver=nomor, img_path=gambar2, caption="", wait_time=10, tab_close=True)
            time.sleep(15)

            print(f"Mengirim pesan teks ke {nomor}")
            kit.sendwhatmsg_instantly(nomor, pesan, wait_time=10, tab_close=True)
            time.sleep(15)

        except Exception as e:
            print(f"Gagal kirim ke {nomor}: {e}")
