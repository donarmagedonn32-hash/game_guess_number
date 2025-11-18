import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from ui import GuessNumberUI
from config import TITLE_GAME
from sound import set_sound_enabled, sound_enabled, play_background_music, stop_background_music

class MainMenu:
    def __init__(self, root):
        self.root = root
        self.root.title(TITLE_GAME)
        self.root.geometry("700x500")
        self.root.minsize(700, 500)

        # --- Загружаем фон ---
        self.bg_image = Image.open("fon_menu.jpg")
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)

        # --- Метка с фоном ---
        self.bg_label = tk.Label(self.root, image=self.bg_photo)
        self.bg_label.place(relwidth=1, relheight=1)

        # --- Основной фрейм меню поверх фона ---
        self.frame = tk.Frame(self.root, bg="#ffffff")  # обычный белый фон
        self.frame.place(relx=0.5, rely=0.5, anchor="center")

        # --- Заголовок ---
        tk.Label(
            self.frame,
            text="Добро пожаловать в игру!",
            font=("Arial", 18, "bold"),
            bg="#ffffff"
        ).pack(pady=40)

        # --- Кнопка "Играть" ---
        tk.Button(
            self.frame,
            text="🎮 Играть",
            font=("Arial", 14),
            width=20,
            bg="#c0ffc0",
            activebackground="#90ee90",
            relief="flat",
            command=self.start_game
        ).pack(pady=10)

        # --- Кнопка "Настройки" ---
        tk.Button(
            self.frame,
            text="⚙️ Настройки",
            font=("Arial", 14),
            width=20,
            bg="#c0dfff",
            activebackground="#9bc2ff",
            relief="flat",
            command=self.open_settings
        ).pack(pady=10)

        # --- Кнопка "Выход" ---
        tk.Button(
            self.frame,
            text="🚪 Выход",
            font=("Arial", 14),
            width=20,
            bg="#ffb6b6",
            activebackground="#ff8a8a",
            relief="flat",
            command=self.exit_game
        ).pack(pady=10)

        # --- Запускаем фоновую музыку ---
        try:
            play_background_music()
        except Exception as e:
            print("Не удалось запустить фоновую музыку:", e)

    def start_game(self):
        """Запуск игры"""
        self.frame.destroy()
        GuessNumberUI(self.root)

    def open_settings(self):
        """Окно настроек"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Настройки")
        settings_window.geometry("350x250")
        settings_window.resizable(False, False)
        settings_window.configure(bg="#e3eaff")

        # --- Вкл/Выкл звук ---
        sound_var = tk.BooleanVar(value=sound_enabled)
        def on_sound_toggle():
            set_sound_enabled(sound_var.get())
        tk.Checkbutton(
            settings_window,
            text="Включить звук",
            variable=sound_var,
            command=on_sound_toggle,
            font=("Arial", 12),
            bg="#e3eaff"
        ).pack(pady=15)

        # --- Изменение размера окна ---
        tk.Label(settings_window, text="Размер окна:", font=("Arial", 12), bg="#e3eaff").pack()
        size_var = tk.StringVar(value="700x500")
        sizes = ["700x500", "800x600", "1000x700", "1200x800"]
        tk.OptionMenu(settings_window, size_var, *sizes).pack(pady=10)

        def apply_settings():
            """Применение настроек"""
            self.root.geometry(size_var.get())
            set_sound_enabled(sound_var.get())
            messagebox.showinfo("Настройки", f"Размер окна изменён на {size_var.get()}!")

        tk.Button(
            settings_window,
            text="Применить",
            font=("Arial", 12),
            command=apply_settings
        ).pack(pady=20)

    def exit_game(self):
        """Выход из игры"""
        try:
            stop_background_music()
        except Exception:
            pass
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = MainMenu(root)
    root.mainloop()
