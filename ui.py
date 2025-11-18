import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageTk
from config import *
from logic import GuessNumber
from sound import play_win_sound, play_error_sound


class GuessNumberUI:
    def __init__(self, root):
        # Настройки CustomTkinter
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        # Настройка окна
        self.root = root
        self.root.title(TITLE_GAME)
        self.root.geometry("700x500")
        self.root.minsize(700, 500)
        self.root.resizable(True, True)

        # Загружаем исходное изображение фона
        self.original_bg = Image.open(BACKGROUND_IMG)
        self.bg_photo = ImageTk.PhotoImage(self.original_bg)
        self.bg_label = ctk.CTkLabel(self.root, image=self.bg_photo, text="")
        self.bg_label.place(relwidth=1, relheight=1)

        # Игра
        self.game = GuessNumber()

        # Поле ввода
        self.entry = ctk.CTkEntry(self.root, font=FONT_MAIN, width=200, height=40, corner_radius=10)
        self.entry.pack(pady=10)

        # Кнопки
        self.button_check = ctk.CTkButton(
            self.root,
            text="Проверить",
            font=FONT_MAIN,
            corner_radius=15,
            height=40,
            command=self.check_number
        )
        self.button_check.pack(pady=5)

        self.button_back = ctk.CTkButton(
            self.root,
            text="Вернуться в меню",
            font=("Arial", 12, "bold"),
            fg_color="#aaaaaa",
            hover_color="#888888",
            corner_radius=15,
            height=35,
            command=self.back_to_menu
        )
        self.button_back.pack(pady=5)

        # Результат
        self.result_label = ctk.CTkLabel(
            self.root,
            text="",
            font=FONT_RESULT,
            text_color=TEXT_COLOR,
            fg_color="#ffffff",
            corner_radius=10
        )
        self.result_label.pack(pady=5)

        # Счётчик попыток
        self.attempts_label = ctk.CTkLabel(
            self.root,
            text=f"Осталось попыток: {self.game.attemps_left}",
            font=("Arial", 11, "bold"),
            text_color="#333333",
            fg_color="#d0e0ff",
            corner_radius=10
        )
        self.attempts_label.place(relx=1.0, rely=1.0, x=-10, y=-10, anchor="se")

        # Виртуальная клавиатура
        self.keyboard_frame = None
        if ENABLE_VIRTUAL_KEYBOARD:
            self.create_virtual_keyboard()

        # Базовые размеры
        self.base_width = 700
        self.base_height = 500

        # Привязка события изменения окна
        self.root.bind("<Configure>", self.on_resize)

    def create_virtual_keyboard(self):
        if self.keyboard_frame:
            self.keyboard_frame.destroy()

        self.keyboard_frame = ctk.CTkFrame(self.root, fg_color="#dddddd", corner_radius=15)
        self.keyboard_frame.pack(pady=10)

        for row in KEYBOARD_LAYOUT:
            row_frame = ctk.CTkFrame(self.keyboard_frame, fg_color="transparent")
            row_frame.pack()
            for key in row:
                ctk.CTkButton(
                    row_frame,
                    text=key,
                    width=50,
                    height=40,
                    corner_radius=12,
                    font=("Arial", 12, "bold"),
                    command=lambda k=key: self.handle_key(k)
                ).pack(side="left", padx=4, pady=4)

    def handle_key(self, key):
        if key == "←":
            current = self.entry.get()
            self.entry.delete(0, "end")
            self.entry.insert(0, current[:-1])
        elif key == "OK":
            self.check_number()
        else:
            self.entry.insert("end", key)

    def check_number(self):
        guess = self.entry.get()
        result = self.game.check_number(guess)
        self.entry.delete(0, "end")  # очищаем строку после проверки

        self.result_label.configure(text=result)
        self.attempts_label.configure(text=f"Осталось попыток: {self.game.attemps_left}")

        if "Введите целое число" in result or "в диапазоне" in result:
            play_error_sound()
        elif "Попытки закончились" in result:
            play_error_sound()
            messagebox.showinfo("Конец игры", "Попытки закончились! Начните новую игру.")
            self.game.reset_game()
            self.result_label.configure(text="")
            self.attempts_label.configure(text=f"Осталось попыток: {self.game.attemps_left}")
        elif "Поздравляем" in result:
            play_win_sound()
            messagebox.showinfo("Победа!", result)
            self.game.reset_game()
            self.result_label.configure(text="")
            self.attempts_label.configure(text=f"Осталось попыток: {self.game.attemps_left}")

    def on_resize(self, event):
        """Адаптивное масштабирование и обновление фона"""
        if event.width < 300 or event.height < 200:
            return

        # Масштабирование фона
        resized_bg = self.original_bg.resize((event.width, event.height))
        self.bg_photo = ImageTk.PhotoImage(resized_bg)
        self.bg_label.configure(image=self.bg_photo)

        # Масштаб интерфейса
        scale = min(event.width / self.base_width, event.height / self.base_height)
        font_main = ("Arial", int(12 * scale))
        font_result = ("Arial", int(11 * scale))
        font_bold = ("Arial", int(14 * scale), "bold")

        self.entry.configure(font=font_main, height=max(30, int(40 * scale)))
        self.button_check.configure(font=font_main, height=max(35, int(40 * scale)))
        self.button_back.configure(font=font_main, height=max(30, int(35 * scale)))
        self.result_label.configure(font=font_result)
        self.attempts_label.configure(font=("Arial", int(10 * scale)))

        # Масштаб кнопок клавиатуры
        if ENABLE_VIRTUAL_KEYBOARD and self.keyboard_frame:
            for child in self.keyboard_frame.winfo_children():
                for btn in child.winfo_children():
                    btn.configure(
                        width=max(40, int(50 * scale)),
                        height=max(30, int(40 * scale)),
                        font=("Arial", int(12 * scale), "bold")
                    )

    def back_to_menu(self):
        from menu import MainMenu
        for widget in self.root.winfo_children():
            widget.destroy()
        MainMenu(self.root)


if __name__ == "__main__":
    root = ctk.CTk()
    app = GuessNumberUI(root)
    root.mainloop()
