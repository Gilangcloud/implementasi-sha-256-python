
#pseudocode
# MULAI
#   baca teks
#   lengkapi data
#   potong data menjadi blok
#   isi delapan wadah dengan angka awal
#   UNTUK setiap blok
#       siapkan 64 potongan angka
#       aduk 64 putaran
#       tambahkan hasilnya ke wadah
#   SELESAI UNTUK
#   gabungkan isi wadah
#   tampilkan sidik jari
# SELESAI



import hashlib

teks = input("Ketik sebuah kata: ")
sidik_jari = hashlib.sha256(teks.encode()).hexdigest()
print("Sidik jari:", sidik_jari)
