"""DIGITOPIA - Pastel Number Guessing Game"""
import tkinter as tk
from tkinter import messagebox, simpledialog
from classes.game_manager import GameManager
from classes.leaderboard import Leaderboard
class DigitopiaApp(tk.Tk):
    BG = '#FFF8F3'
    PANEL = '#FFF0E8'
    WHITE = '#FFFFFF'
    LIGHT = '#F2EAFF'
    PURPLE = '#A78BFA'
    CYAN = '#65BFD0'
    GREEN = '#78C9A5'
    ORANGE = '#F2BE73'
    RED = '#E99AA8'
    TEXT = '#51465F'
    MUTED = '#95899F'
    BORDER = '#EADFF0'
    def __init__(self):
        super().__init__()
        self.title('DIGITOPIA | Secret Number Challenge')
        self.geometry('1100x720')
        self.minsize(850, 620)
        self.configure(bg=self.BG)
        self.manager = GameManager()
        self.leaderboard = Leaderboard()
        self.player_name = 'Player'
        self.session = None
        self.show_home()
    def clear_page(self):
        for widget in self.winfo_children():
            widget.destroy()
    def label(self, parent, text, size=11, color=None, bold=False, bg=None, **kwargs):
        return tk.Label(parent, text=text, bg=bg or self.WHITE, fg=color or self.TEXT, font=('Segoe UI', size, 'bold' if bold else 'normal'), **kwargs)
    def card(self, parent, color=None, padx=22, pady=20):
        return tk.Frame(parent, bg=color or self.WHITE, padx=padx, pady=pady, highlightthickness=1, highlightbackground=self.BORDER)
    def button(self, parent, text, command, primary=True, color=None):
        bg = color or (self.PURPLE if primary else self.LIGHT)
        return tk.Button(parent, text=text, command=command, bg=bg, fg=self.TEXT, activebackground=self.BORDER, activeforeground=self.TEXT, relief='flat', bd=0, font=('Segoe UI', 10, 'bold'), padx=20, pady=10, cursor='hand2')
    def rounded_button(self, parent, text, command, color, text_color=None):
        """Tombol oval berbasis Canvas agar sudut benar-benar membulat."""
        canvas = tk.Canvas(
            parent, height=56, bg=self.PANEL,
            highlightthickness=0, bd=0, cursor="hand2"
        )
        canvas.pack(fill="x", pady=7)
        def draw(_event=None, fill=color):
            canvas.delete("all")
            width = max(canvas.winfo_width(), 240)
            height = canvas.winfo_height()
            radius = height // 2
            points = [
                radius, 2, width-radius, 2,
                width-2, 2, width-2, height-2,
                width-radius, height-2, radius, height-2,
                2, height-2, 2, 2
            ]
            canvas.create_polygon(
                points, smooth=True, splinesteps=24,
                fill=fill, outline=fill
            )
            canvas.create_text(
                width // 2, height // 2, text=text,
                fill=text_color or self.WHITE,
                font=("Segoe UI", 11, "bold")
            )
        canvas.bind("<Configure>", draw)
        canvas.bind("<Button-1>", lambda _event: command())
        canvas.bind("<Enter>", lambda _event: canvas.config(cursor="hand2"))
        return canvas
    def header(self, subtitle):
        frame = tk.Frame(self, bg=self.BG)
        frame.pack(fill='x', padx=38, pady=(22, 12))
        self.label(frame, '✿  DIGITOPIA', 16, self.CYAN, True, self.BG).pack(side='left')
        self.label(frame, subtitle, 9, self.MUTED, bg=self.BG).pack(side='right')
    def heading(self, parent, title, subtitle):
        self.label(parent, title, 23, self.TEXT, True).pack(pady=(10, 5))
        self.label(parent, subtitle, 10, self.MUTED).pack(pady=(0, 20))
    def draw_cloud(self, canvas, x, y, scale=1):
        canvas.create_oval(x, y + 15 * scale, x + 65 * scale, y + 48 * scale, fill=self.WHITE, outline='')
        canvas.create_oval(x + 18 * scale, y, x + 58 * scale, y + 45 * scale, fill=self.WHITE, outline='')
        canvas.create_oval(x + 42 * scale, y + 13 * scale, x + 88 * scale, y + 48 * scale, fill=self.WHITE, outline='')
    def home_illustration(self, parent):
        """Menggambar ilustrasi karakter dan dekorasi langsung dengan Tkinter Canvas."""
        art = tk.Canvas(
            parent, bg=self.PANEL, highlightthickness=0,
            height=560, width=360
        )
        art.pack(fill="x", expand=False, padx=4, pady=(4, 0))
        def draw(_event=None):
            art.delete("all")
            w = max(art.winfo_width(), 320)
            # Area gambar tetap memakai koordinat desain 390 px agar
            # posisi pelangi dan karakter TIDAK berubah.
            h = 390
            # Pelangi di belakang karakter
            rainbow = ["#F4A9BE", "#F7D58E", "#A9DCC8", "#C6B2ED"]
            for i, color in enumerate(rainbow):
                art.create_arc(
                    35 + i * 10, 25 + i * 10,
                    w - 15 - i * 10, h * 0.78 - i * 10,
                    start=5, extent=170, style="arc",
                    outline=color, width=10
                )
            # Awan dan bintang
            self.draw_cloud(art, 14, 48, 0.62)
            art.create_text(w - 48, 38, text="✦", fill="#F6C978",
                            font=("Segoe UI", 23, "bold"))
            art.create_text(w - 35, h * 0.58, text="✧", fill="#D8B8F0",
                            font=("Segoe UI", 23, "bold"))
            # Posisi dan skala karakter
            cx = w * 0.47
            cy = h * 0.43 + 83
            s = min(w / 360, h / 390, 1.08)
            def oval(x1, y1, x2, y2, fill, outline="", width=1):
                art.create_oval(
                    cx + x1*s, cy + y1*s, cx + x2*s, cy + y2*s,
                    fill=fill, outline=outline, width=max(1, int(width*s))
                )
            def line(points, fill, width=3, smooth=True):
                coords = []
                for x, y in points:
                    coords.extend((cx + x*s, cy + y*s))
                art.create_line(
                    *coords, fill=fill, width=max(1, int(width*s)),
                    smooth=smooth, capstyle=tk.ROUND, joinstyle=tk.ROUND
                )
            # Rambut belakang
            oval(-112, -94, 112, 128, "#9A665A", "#704A4B", 3)
            oval(-100, -112, 100, 90, "#A87364", "#704A4B", 2)
            # Badan dan baju
            art.create_polygon(
                cx-48*s, cy+73*s, cx+42*s, cy+70*s,
                cx+62*s, cy+154*s, cx-57*s, cy+154*s,
                fill="#A98BE8", outline="#795DAD", width=2
            )
            # Kerah baju
            art.create_polygon(
                cx-23*s, cy+72*s, cx+23*s, cy+72*s,
                cx+9*s, cy+96*s, cx-10*s, cy+96*s,
                fill="#F5B7D0", outline="#795DAD", width=1
            )
            # Tangan kanan terangkat
            line([(38, 91), (67, 68), (76, 36)], "#A87364", 19)
            oval(63, 20, 87, 49, "#F6C6AE", "#704A4B", 2)
            line([(72, 30), (76, 12)], "#F6C6AE", 8)
            line([(80, 31), (91, 18)], "#F6C6AE", 7)
            # Tangan kiri
            line([(-42, 91), (-58, 119), (-35, 137)], "#F6C6AE", 17)
            oval(-47, 124, -22, 148, "#F6C6AE", "#704A4B", 2)
            # Wajah
            oval(-83, -91, 83, 91, "#FFD9C7", "#704A4B", 2)
            # Poni
            art.create_polygon(
                cx-78*s, cy-49*s, cx-54*s, cy-101*s,
                cx-8*s, cy-112*s, cx+47*s, cy-89*s,
                cx+75*s, cy-53*s, cx+37*s, cy-66*s,
                cx+12*s, cy-44*s, cx-8*s, cy-71*s,
                cx-38*s, cy-43*s,
                fill="#A87364", outline="#704A4B", width=2,
                smooth=True
            )
            line([(-42, -72), (-30, -35), (-45, -15)], "#80564F", 2)
            line([(12, -76), (23, -46), (14, -23)], "#80564F", 2)
            # Mata, pipi, hidung, dan senyum
            oval(-48, -22, -34, -2, "#60474A")
            oval(34, -22, 48, -2, "#60474A")
            oval(-57, 5, -28, 19, "#F4A8A9")
            oval(28, 5, 57, 19, "#F4A8A9")
            oval(-5, -2, 5, 8, "#E9A58F")
            line([(-13, 18), (0, 27), (15, 17)], "#A84E5B", 3)
            # Pita rambut
            oval(-101, -102, -45, -52, "#F3A7C5", "#9B5D7D", 2)
            art.create_polygon(
                cx-76*s, cy-78*s, cx-126*s, cy-111*s,
                cx-119*s, cy-58*s, cx-85*s, cy-63*s,
                fill="#F3A7C5", outline="#9B5D7D", width=2
            )
            art.create_polygon(
                cx-70*s, cy-80*s, cx-41*s, cy-126*s,
                cx-39*s, cy-69*s, cx-66*s, cy-62*s,
                fill="#F3A7C5", outline="#9B5D7D", width=2
            )
            oval(-82, -88, -62, -68, "#F7C2D6", "#9B5D7D", 1)
            # Ujung rambut dan aksesori bintang
            oval(-101, 33, -78, 104, "#A87364", "#704A4B", 2)
            oval(76, 22, 101, 93, "#A87364", "#704A4B", 2)
            art.create_text(cx + 112*s, cy - 125*s, text="★",
                            fill="#FFD76F", font=("Segoe UI", int(42*s), "bold"))
            art.create_text(cx + 112*s, cy - 125*s, text="•",
                            fill="#9A78C8", font=("Segoe UI", int(18*s), "bold"))

            # Angka berada 1 cm (sekitar 38 px) di bawah batas bawah karakter.
            numbers = (1, 3, 2, 5, 4, 7, 6, 9, 8)
            slot = (w - 36) / len(numbers)
            chip_w = min(34, slot - 5)
            chip_h = 38
            character_bottom = cy + 154 * s
            chip_y = character_bottom + 38
            for index, number in enumerate(numbers):
                center_x = 18 + slot * index + slot / 2
                x1, x2 = center_x - chip_w / 2, center_x + chip_w / 2
                y1, y2 = chip_y - chip_h / 2, chip_y + chip_h / 2
                art.create_rectangle(
                    x1, y1, x2, y2, fill="#F5E8FF", outline=""
                )
                art.create_text(
                    center_x, chip_y, text=str(number),
                    fill=self.PURPLE, font=("Segoe UI", 12, "bold")
                )

            # Awan putih dan simbol love berada tepat di bawah deretan angka.
            decoration_y = chip_y + 68
            self.draw_cloud(art, 24, decoration_y - 20, 0.58)
            art.create_text(
                w - 42, decoration_y + 2, text="♡",
                fill="#EFAFCB", font=("Segoe UI", 25, "bold")
            )
        art.bind("<Configure>", draw)
        return art
    def show_home(self):
        self.clear_page()
        self.header("Temukan angka rahasia dan kumpulkan skor tertinggi")
        shell = tk.Frame(self, bg=self.BG)
        shell.pack(expand=True, fill="both", padx=18, pady=(4, 18))
        panel = tk.Frame(
            shell, bg=self.PANEL, highlightthickness=2,
            highlightbackground=self.BORDER, bd=0
        )
        panel.pack(expand=True, fill="both")
        # Dua kolom utama: ilustrasi di kiri dan menu di kanan.
        panel.grid_columnconfigure(0, weight=5, uniform="home")
        panel.grid_columnconfigure(1, weight=7, uniform="home")
        panel.grid_rowconfigure(0, weight=1)
        left = tk.Frame(panel, bg=self.PANEL)
        left.grid(row=0, column=0, sticky="nsew", padx=(12, 2), pady=(8, 12))
        # Ilustrasi memiliki tinggi tetap agar angka dapat ditempatkan
        # sekitar 2 cm di bawah karakter, bukan di dasar panel.
        self.home_illustration(left)
        right = tk.Frame(panel, bg=self.PANEL)
        right.grid(row=0, column=1, sticky="nsew",
                   padx=(10, 30), pady=(30, 12))
        right.grid_columnconfigure(0, weight=1)
        self.label(right, "✦", 22, self.ORANGE, True, self.PANEL).grid(
            row=0, column=0, sticky="e")
        self.label(right, "DIGITOPIA", 30, self.PURPLE, True,
                   self.PANEL).grid(row=1, column=0, pady=(2, 0))
        self.label(right, "LET'S PLAY & HAVE SOME FUN!", 17, self.TEXT,
                   True, self.PANEL).grid(row=2, column=0, pady=(0, 14))
        self.label(
            right,
            "Asah logika, gunakan strategi, dan temukan angka rahasia\n"
            "sebelum kesempatanmu habis.",
            11, self.MUTED, bg=self.PANEL, justify="center"
        ).grid(row=3, column=0, pady=(0, 20))
        actions = tk.Frame(right, bg=self.PANEL)
        actions.grid(row=4, column=0, sticky="ew", padx=18, pady=(2, 0))
        actions.grid_columnconfigure(0, weight=1)
        self.rounded_button(
            actions, "▶   MULAI BERMAIN", self.show_level, self.PURPLE
        )
        self.rounded_button(
            actions, "🏆   LEADERBOARD", self.show_leaderboard, "#EDE2FF",
            self.TEXT
        )
        self.rounded_button(
            actions, "↪   KELUAR", self.confirm_exit, "#F8D3E2", self.TEXT
        )
        # Slogan berada di bawah tombol Keluar, dengan jarak sekitar 2 cm.
        slogan = tk.Frame(right, bg=self.PANEL)
        slogan.grid(row=5, column=0, sticky="ew", pady=(72, 0))
        self.label(
            slogan, "♡  THINK • GUESS • HAVE FUN  ♡",
            10, self.CYAN, True, self.PANEL
        ).pack(anchor="center")
    def confirm_exit(self):
        if messagebox.askyesno('Keluar', 'Yakin ingin keluar dari game?'):
            self.destroy()
    def show_level(self):
        self.clear_page()
        self.header('Pilih tingkat tantanganmu')
        wrapper = tk.Frame(self, bg=self.BG)
        wrapper.pack(expand=True, fill='both', padx=45, pady=15)
        self.heading(wrapper, 'PILIH LEVEL FAVORITMU', 'Setiap level memiliki tingkat kesulitan berbeda.')
        levels = [
            ('EASY', 'Pemanasan dulu!', 'Tantangan lebih santai', '☀', self.GREEN, 'Easy'),
            ('MEDIUM', 'Saatnya strategi!', 'Tantangan menengah', '✿', self.ORANGE, 'Medium'),
            ('HARD', 'Berani mencoba?', 'Tantangan lebih sulit', '★', self.RED, 'Hard')
        ]
        area = tk.Frame(wrapper, bg=self.BG)
        area.pack(fill='x', pady=(4, 0))
        for title, desc, detail, symbol, color, level in levels:
            panel = self.card(area, self.WHITE, 17, 14)
            panel.configure(height=390)
            panel.pack(side='left', expand=True, fill='x', padx=8, pady=2)
            panel.pack_propagate(False)
            # Ikon level dibuat lebih besar dan tebal agar lebih menonjol.
            self.label(panel, symbol, 42, color, True).pack(pady=(18, 12))
            self.label(panel, title, 20, color, True).pack()
            self.label(panel, desc, 10, self.TEXT, True).pack(pady=(14, 5))
            self.label(panel, detail, 9, self.MUTED).pack()
            self.button(panel, 'PILIH LEVEL', lambda lv=level: self.start_game(lv), color=color).pack(fill='x', pady=(24, 0))
        self.button(wrapper, '← KEMBALI KE MENU', self.show_home, False).pack(pady=18)
    def start_game(self, level):
        while True:
            name = simpledialog.askstring('Nama Pemain', 'Masukkan nama pemain:', parent=self)
            if name is None:
                return
            name = name.strip()
            if name:
                self.player_name = name[:25]
                break
            messagebox.showwarning('Nama kosong', 'Nama pemain wajib diisi.')
        try:
            self.session = self.manager.choose_level(level)
        except (ValueError, RuntimeError) as error:
            messagebox.showerror('Kesalahan', str(error))
            return
        self.show_game()
    def show_game(self):
        self.clear_page()
        self.header(f'Player: {self.player_name}')
        low, high = self.session.get_range()
        main = tk.Frame(self, bg=self.BG)
        main.pack(expand=True, fill='both', padx=30, pady=12)
        game = self.card(main, self.WHITE, 24, 22)
        game.pack(side='left', fill='both', expand=True, padx=(0, 12))
        colors = {'Easy': self.GREEN, 'Medium': self.ORANGE, 'Hard': self.RED}
        accent = colors.get(self.session.level, self.PURPLE)
        self.label(game, f'LEVEL {self.session.level.upper()}', 11, accent, True).pack(anchor='w')
        self.label(game, 'Temukan Angka Rahasia!', 22, self.TEXT, True).pack(anchor='w', pady=(12, 5))
        self.label(game, f'Tebak angka dari {low} sampai {high}', 10, self.MUTED).pack(anchor='w')
        self.status_label = self.label(game, 'Masukkan tebakan pertamamu!', 11, self.CYAN, True, bg=self.LIGHT, padx=12, pady=13, wraplength=450, justify='center')
        self.status_label.pack(fill='x', pady=22)
        input_row = tk.Frame(game, bg=self.WHITE)
        input_row.pack(fill='x', pady=5)
        self.guess_entry = tk.Entry(input_row, font=('Segoe UI', 18, 'bold'), justify='center', bg='#FFFCFA', fg=self.TEXT, insertbackground=self.TEXT, relief='flat', highlightthickness=1, highlightbackground=self.BORDER)
        self.guess_entry.pack(side='left', fill='x', expand=True, ipady=10, padx=(0, 8))
        self.guess_entry.bind('<Return>', lambda event: self.submit_guess())
        self.button(input_row, 'TEBAK ♡', self.submit_guess).pack(side='right')
        self.label(game, 'PETUNJUK', 9, self.MUTED, True).pack(anchor='w', pady=(24, 7))
        self.info_label = self.label(game, 'Gunakan petunjuk untuk menemukan angka.', 10, self.TEXT, bg=self.WHITE, wraplength=450, justify='left')
        self.info_label.pack(anchor='w')
        self.label(game, 'RIWAYAT TEBAKAN', 9, self.MUTED, True).pack(anchor='w', pady=(24, 7))
        self.history_label = self.label(game, 'Belum ada tebakan.', 10, self.MUTED, bg=self.WHITE, wraplength=450, justify='left')
        self.history_label.pack(anchor='w')
        side = tk.Frame(main, bg=self.BG, width=245)
        side.pack(side='right', fill='y', padx=(12, 0))
        side.pack_propagate(False)
        self.label(side, 'GAME STATUS', 13, self.TEXT, True, self.BG).pack(anchor='w', pady=(5, 12))
        self.attempt_card = self.stat_card(side, 'Kesempatan tersisa', '-', self.ORANGE)
        self.attempt_card.pack(fill='x', pady=6)
        self.count_card = self.stat_card(side, 'Total percobaan', '0', self.CYAN)
        self.count_card.pack(fill='x', pady=6)
        self.score_card = self.stat_card(side, 'Skor saat ini', '0', self.GREEN)
        self.score_card.pack(fill='x', pady=6)
        tips = self.card(side, self.PANEL, 13, 13)
        tips.pack(fill='x', pady=16)
        self.label(tips, 'TIPS CERDAS ✦', 10, self.ORANGE, True, self.PANEL).pack(anchor='w')
        self.label(tips, 'Perhatikan petunjuk terlalu tinggi atau terlalu rendah untuk mempersempit pilihan angka.', 9, self.MUTED, bg=self.PANEL, wraplength=190, justify='left').pack(anchor='w', pady=7)
        self.update_game_info()
        self.guess_entry.focus_set()
        bottom = tk.Frame(self, bg=self.BG)
        bottom.pack(fill='x', pady=(0, 14))
        self.button(bottom, '♡  MENU UTAMA', self.back_home, False).pack(anchor='center', ipadx=35)
    def stat_card(self, parent, title, value, accent):
        panel = self.card(parent, self.LIGHT, 14, 12)
        self.label(panel, title.upper(), 8, self.MUTED, True, self.LIGHT).pack(anchor='w')
        self.label(panel, value, 21, accent, True, self.LIGHT).pack(anchor='w', pady=(5, 0))
        return panel
    def update_game_info(self):
        self.attempt_card.winfo_children()[1].config(text=str(self.session.get_attempts_left()))
        self.count_card.winfo_children()[1].config(text=str(self.session.get_attempt_count()))
        self.score_card.winfo_children()[1].config(text=str(self.session.get_score()))
        history = self.session.get_guess_history()
        self.history_label.config(text='  •  '.join(map(str, history)) if history else 'Belum ada tebakan.')
    def submit_guess(self):
        raw = self.guess_entry.get().strip()
        if not raw:
            messagebox.showwarning('Input kosong', 'Masukkan angka terlebih dahulu.')
            return
        try:
            number = int(raw)
        except ValueError:
            messagebox.showwarning('Input tidak valid', 'Tebakan harus berupa bilangan bulat.')
            self.guess_entry.delete(0, tk.END)
            return
        result = self.manager.submit_guess(number)
        self.status_label.config(text=result, fg=self.CYAN)
        self.info_label.config(text=result)
        status = self.session.get_status()
        if status == 'Win':
            self.update_game_info()
            self.finish_game(True)
            return
        if status == 'Lose':
            self.update_game_info()
            self.finish_game(False)
            return
        self.guess_entry.delete(0, tk.END)
        self.update_game_info()
        self.guess_entry.focus_set()
    def back_home(self):
        if messagebox.askyesno('Kembali ke menu', 'Apakah kamu yakin ingin mengakhiri permainan?'):
            self.show_home()
    def finish_game(self, won):
        score = self.session.get_score()
        attempts = self.session.get_attempt_count()
        secret = self.session.get_secret_number()
        if won:
            try:
                self.leaderboard.add_score(self.player_name, self.session.level, score, attempts)
            except OSError as error:
                messagebox.showerror('Leaderboard', str(error))
            title = 'YAY! KAMU MENANG ♡'
            accent = self.GREEN
            message = f'Hebat, {self.player_name}!\n\nAngka rahasia : {secret}\nPercobaan : {attempts}\nSkor akhir : {score}'
        else:
            title = 'GAME OVER'
            accent = self.RED
            message = f'Jangan menyerah, {self.player_name}!\n\nAngka rahasia : {secret}\nJumlah percobaan : {attempts}\nAyo coba lagi!'
        popup = tk.Toplevel(self)
        popup.title('DIGITOPIA')
        popup.geometry('460x390')
        popup.resizable(False, False)
        popup.configure(bg=self.PANEL)
        popup.transient(self)
        popup.grab_set()
        popup.update_idletasks()
        x = (popup.winfo_screenwidth() - 460) // 2
        y = (popup.winfo_screenheight() - 390) // 2
        popup.geometry(f'460x390+{x}+{y}')
        self.label(popup, '✦ DIGITOPIA ✦', 10, self.PURPLE, True, self.PANEL).pack(pady=(25, 8))
        self.label(popup, title, 24, accent, True, self.PANEL).pack(pady=10)
        self.label(popup, message, 12, self.TEXT, bg=self.PANEL, justify='center').pack(pady=15)
        self.label(popup, 'Skor berhasil disimpan!' if won else 'Tetap semangat dan coba kembali!', 9, self.MUTED, bg=self.PANEL).pack(pady=5)
        actions = tk.Frame(popup, bg=self.PANEL)
        actions.pack(pady=22)
        self.button(actions, 'MAIN LAGI', lambda: self.popup_action(popup, self.show_level)).pack(side='left', padx=7)
        self.button(actions, 'MENU UTAMA', lambda: self.popup_action(popup, self.show_home), False).pack(side='left', padx=7)
    def popup_action(self, popup, action):
        popup.destroy()
        action()
    def show_leaderboard(self):
        self.clear_page()
        self.header('Pemain dengan skor terbaik')
        wrapper = tk.Frame(self, bg=self.BG)
        wrapper.pack(fill='both', expand=True, padx=100, pady=(4, 12))

        panel = self.card(wrapper, self.WHITE, 22, 12)
        panel.pack(fill='x', pady=(0, 8))
        self.label(panel, '♕ LEADERBOARD', 23, self.TEXT, True).pack(pady=(2, 3))
        self.label(panel, 'Sepuluh pemain dengan skor tertinggi.', 10, self.MUTED).pack(pady=(0, 14))

        table = tk.Frame(panel, bg=self.WHITE)
        table.pack(fill='x')
        widths = [1, 3, 2, 1.5]
        titles = ['RANK', 'NAMA PEMAIN', 'LEVEL', 'SKOR']

        def make_row(parent, values, colors, bg, height, header=False):
            row = tk.Frame(parent, bg=bg, height=height)
            row.pack(fill='x', pady=(0, 2))
            row.pack_propagate(False)
            for col, (value, weight, color) in enumerate(zip(values, widths, colors)):
                cell = tk.Frame(row, bg=bg)
                cell.pack(side='left', fill='both', expand=True)
                self.label(cell, value, 9 if header else 10, color, True, bg,
                           anchor='center').pack(fill='both', expand=True)

        make_row(table, titles, [self.PURPLE] * 4, self.LIGHT, 40, True)
        scores = self.leaderboard.get_scores()
        if not scores:
            self.label(table, 'Belum ada riwayat skor.\nMainkan game untuk mengisi leaderboard!',
                       11, self.MUTED, bg=self.WHITE, justify='center').pack(fill='x', pady=28)
        else:
            for rank, item in enumerate(scores[:10], 1):
                bg = self.PANEL if rank % 2 else self.WHITE
                values = [f'#{rank}', item.get('player', 'Player'),
                          item.get('level', '-'), str(item.get('score', 0))]
                colors = [self.ORANGE if rank == 1 else self.TEXT,
                          self.TEXT, self.MUTED, self.GREEN]
                make_row(table, values, colors, bg, 38)

        self.button(wrapper, '← KEMBALI KE MENU',
                    self.show_home, False).pack(pady=(4, 0), anchor='center')

if __name__ == '__main__':
    app = DigitopiaApp()
    app.mainloop()
