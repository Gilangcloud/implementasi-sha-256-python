# SHA-2 dari Nol dengan Python

Implementasi algoritma SHA-2 (Secure Hash Algorithm 2) untuk tujuan belajar,
dibuat sebagai tugas Ujian Akhir Semester.

Mata kuliah : [nama mata kuliah]
Dosen       : [nama dosen]
Pembuat     : [nama dan kelas Anda]
Video       : [tautan YouTube]

## Isi repositori

| Berkas | Fungsi |
| --- | --- |
| `sha2.py` | Implementasi SHA-2 dari nol, mendukung 6 varian, dilengkapi uji otomatis |
| `demo.py` | Contoh penggunaan: cek berkas, HMAC, penyimpanan kata sandi, dan simulasi penambangan |

Varian yang didukung: SHA-224, SHA-256, SHA-384, SHA-512, SHA-512/224, SHA-512/256.

## Cara menjalankan

Kebutuhan: Python 3.8 atau lebih baru. Tidak perlu memasang pustaka tambahan.

```bash
python sha2.py          # menjalankan uji otomatis
python sha2.py abc      # menghitung hash teks "abc" dengan semua varian
python demo.py          # menjalankan demo aplikasi
```

Keluaran yang diharapkan:

```
Semua uji LULUS
```

Contoh hasil SHA-256 untuk teks `abc`:

```
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

## Cara kerja singkat

1. Data dilengkapi (padding) lalu dipotong menjadi blok.
2. Tiap blok dikembangkan menjadi 64 atau 80 potongan angka.
3. Delapan wadah diaduk selama 64 atau 80 putaran.
4. Isi wadah digabung menjadi sidik jari akhir.

## Catatan

Kode ini dibuat untuk belajar. Untuk aplikasi nyata, gunakan pustaka standar
seperti `hashlib`, karena sudah dioptimalkan dan diaudit.

## Lisensi

MIT
