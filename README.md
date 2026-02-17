# Queens Linkedin Brute Force Solver
## IF2211 Strategi Algoritma - Tucil I

## Penjelasan program
Program ini adalah program solver secara brute force untuk permainan Queens Linkedin Game yang menerima sebuah input file berupa .txt berisi sebuah matrix  huruf N x N, dimana setiap hurufnya merepresentasikan warna. Program ini akan menempatkan 1 Queen disetiap warnanya dengan aturan sebagai berikut:
- Tidak boleh ada dua queen pada baris yang sama
- Tidak boleh ada dua queen pada kolom yang sama
- Tidak boleh ada dua queen yang bertetanggaan secara diagonal (berbeda 1 petak kolom dan 1 petak baris)

Program akan menampilkan:
- Board dengan queen apabila memiliki solusi
- Waktu pencarian (ms)
- Jumlah kasus yang ditinjau 

Program juga memungkinkan untuk menyimpan jawaban dalam bentuk file .txt ataupun image

---

## Requirement daan Instalasi
- Bahasa : Python
- Libary : tkinter dan Pillow

Lakukan instalasi untuk library tersebut apabila belum
```
pip install tkinter
pip install pillow
```

## Cara Kompilasi
Program tidak perlu dikompilasi

## Cara Menjalankan Program 
- Recommended : jalanin di Linux / WSL (Live update nya cepet yh T-T) -> Ga lemot mksdnya
- Pastikan Anda berada di directory Tucil1_13524097
- Pindah ke directory src
```
cd src
```
- Jalankan gui.py untuk menjalankan program
```
python3 gui.py
```
- Anda akan diarahkan ke halaman pertama, klik tombol Upload File dan masukkan file .txt berisi matrix N x N
- Tunggu beberapa saat sambil program mengiterasikan proses brute force nya pada layar
- Setelah roses iterasi selesai akan diarahkan ke halaman hasil
- Terdapat 3 tombol yaitu:
  1. Try Again -> untuk mencoba input lain atau input yang sama
  2. Save as Txt -> untuk menyimpan jawaban dalam bentuk .txt
  3. Save as Image -> untuk menyimpan jawaban dalam bentuk image

## Author
Created by: 
Muhammad Faiz Alfada Dharma - 13524097
