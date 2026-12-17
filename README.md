Digitopia 

Fitur
1. Pilihan level dan rentang angka berbeda.
2. Petunjuk Too Low dan Too High.
3. Batas kesempatan per level.
4. Perhitungan skor.
5. Riwayat tebakan.
6. Leaderboard 10 skor tertinggi yang disimpan ke JSON.
7. Halaman Home, Level, Gameplay, Victory, Game Over, dan Leaderboard.

Cara menjalankan
1. Ekstrak folder `Digitopia`.
2. Buka folder Digitopia di VS Code.
3. jalankan file main.py

Cara Bermain Digitopia
1. Jalankan file main.py pada folder digitopia.
2. Klik tombol Mulai Bermain untuk memulai permainan.
3. Pilih tingkat kesulitan yang tersedia:
   - Easy: Menebak angka 1–10 dengan 10 kesempatan.
   - Medium: Menebak angka 1–50 dengan 7 kesempatan.
   - Hard: Menebak angka 1–100 dengan 5 kesempatan.
4. Masukkan nama pemain sebelum memulai permainan.
5. Masukkan angka tebakan pada kolom yang tersedia.
6. Klik tombol TEBAK atau tekan tombol Enter pada keyboard untuk mengirim tebakan.
7. Perhatikan petunjuk yang muncul:
   - Too Low: Angka tebakan terlalu kecil, sehingga pemain harus menebak angka yang lebih tinggi.
   - Too High: Angka tebakan terlalu besar, sehingga pemain harus menebak angka yang lebih rendah.
   - Correct: Angka tebakan sudah benar dan pemain memenangkan permainan.
8. Perhatikan jumlah kesempatan yang tersisa, jumlah percobaan, riwayat tebakan, dan skor selama permainan berlangsung.
9. Jika berhasil menebak angka dengan benar, pemain akan masuk ke halaman Victory yang menampilkan skor dan jumlah percobaan.
10. Jika kesempatan habis sebelum berhasil menebak angka, pemain akan masuk ke halaman Game Over dan mendapatkan informasi mengenai angka yang benar.
11. Skor pemain yang berhasil memenangkan permainan akan disimpan secara otomatis ke dalam leaderboard.
12. Klik tombol Leaderboard pada halaman utama untuk melihat daftar 10 pemain dengan skor tertinggi.
13. Setelah permainan selesai, pemain dapat memilih Main Lagi untuk kembali ke pemilihan tingkat kesulitan atau Menu Utama untuk kembali ke halaman awal.
  
Penerapan OOP
1. Encapsulation:
   - Public: `level`
   - Protected: `_attempt_count`, `_attempts_left`, `_guess_history`
   - Private: `__secret_number`, `__score`, `__status`
   - Getter digunakan untuk membaca data internal.
2. Inheritance: `EasyLevel`, `MediumLevel`, dan `HardLevel` mewarisi `GameSession`.
3. Polymorphism: setiap kelas level melakukan overriding method `calculate_score()`.

