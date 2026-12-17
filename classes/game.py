import random


class GameSession:
    """Logika inti permainan Number Quest."""

    def __init__(self, level, min_number, max_number, attempts, base_score, deduction):
        # PUBLIC: boleh diakses langsung dari luar class.
        self.level = level

        # PROTECTED: konvensi untuk class ini dan class turunannya.
        self._min_number = min_number
        self._max_number = max_number
        self._max_attempts = attempts
        self._attempts_left = attempts
        self._attempt_count = 0
        self._guess_history = []

        # PRIVATE: detail internal permainan.
        self.__secret_number = random.randint(min_number, max_number)
        self.__score = 0
        self.__status = "Playing"
        self.__base_score = base_score
        self.__deduction = deduction

    def check_guess(self, number):
        """Memeriksa tebakan dan mengembalikan pesan hasil."""
        if self.__status != "Playing":
            return "Permainan sudah selesai."

        if not isinstance(number, int):
            return "Masukkan bilangan bulat."

        if not self._min_number <= number <= self._max_number:
            return f"Masukkan angka {self._min_number} sampai {self._max_number}."

        self._attempt_count += 1
        self._attempts_left -= 1
        self._guess_history.append(number)

        if number == self.__secret_number:
            self.__status = "Win"
            self.__score = self.calculate_score()
            return "Correct! Kamu berhasil menebak angka."

        if self._attempts_left <= 0:
            self.__status = "Lose"
            return f"Kesempatan habis! Angka rahasianya {self.__secret_number}."

        if number < self.__secret_number:
            return "Too Low! Coba angka yang lebih besar."
        return "Too High! Coba angka yang lebih kecil."

    def calculate_score(self):
        """Rumus dasar; akan dioverride oleh level turunan."""
        return max(0, self.__base_score - self._attempt_count * self.__deduction)

    # Getter untuk data private / internal.
    def get_score(self):
        return self.__score

    def get_status(self):
        return self.__status

    def get_secret_number(self):
        return self.__secret_number

    def get_attempt_count(self):
        return self._attempt_count

    def get_attempts_left(self):
        return self._attempts_left

    def get_guess_history(self):
        # Mengembalikan salinan agar list internal tidak diubah dari luar.
        return self._guess_history.copy()

    def get_range(self):
        return self._min_number, self._max_number

    def set_level(self, level):
        """Contoh setter dengan validasi untuk atribut public."""
        if isinstance(level, str) and level.strip():
            self.level = level.strip()
