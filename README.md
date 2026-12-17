Number Quest - UAS Pemrograman Berorientasi Objek

Game tebak angka berbasis Python Tkinter dengan tiga level: Easy, Medium, dan Hard.

Fitur
- Pilihan level dan rentang angka berbeda.
- Petunjuk Too Low dan Too High.
- Batas kesempatan per level.
- Perhitungan skor.
- Riwayat tebakan.
- Leaderboard 10 skor tertinggi yang disimpan ke JSON.
- Halaman Home, Level, Gameplay, Victory, Game Over, dan Leaderboard.

Persyaratan
- Python 3.9 atau lebih baru.
- Tkinter (umumnya sudah termasuk pada instalasi Python Windows).

Cara menjalankan
1. Ekstrak folder `NumberQuest`.
2. Buka folder tersebut di VS Code.
3. Buka terminal pada folder utama (folder yang berisi `main.py`).
4. Jalankan:

   ```bash
   python main.py
   ```

Penerapan OOP
- Encapsulation:
  - Public: `level`
  - Protected: `_attempt_count`, `_attempts_left`, `_guess_history`
  - Private: `__secret_number`, `__score`, `__status`
  - Getter digunakan untuk membaca data internal.
- Inheritance: `EasyLevel`, `MediumLevel`, dan `HardLevel` mewarisi `GameSession`.
- Polymorphism: setiap kelas level melakukan overriding method `calculate_score()`.

