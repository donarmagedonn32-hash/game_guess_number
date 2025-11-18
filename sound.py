import pygame

pygame.mixer.init()

# Флаг — включен ли звук
sound_enabled = True

BACKGROUND_MUSIC = "fon.mp3"   # фоновая музыка
WIN_SOUND = "win.mp3"                # при победе
ERROR_SOUND = "bad.mp3"            # при ошибке

def play_background_music():
    """Запускает фоновую музыку в цикле"""
    if sound_enabled:
        try:
            pygame.mixer.music.load(BACKGROUND_MUSIC)
            pygame.mixer.music.play(-1)  # -1 — зациклено
        except Exception as e:
            print("Ошибка при воспроизведении фоновой музыки:", e)

def stop_background_music():
    """Останавливает фоновую музыку"""
    pygame.mixer.music.stop()

def play_win_sound():
    """Проигрывает звук победы"""
    if sound_enabled:
        try:
            pygame.mixer.Sound(WIN_SOUND).play()
        except Exception as e:
            print("Ошибка при воспроизведении звука победы:", e)

def play_error_sound():
    """Проигрывает звук ошибки"""
    if sound_enabled:
        try:
            pygame.mixer.Sound(ERROR_SOUND).play()
        except Exception as e:
            print("Ошибка при воспроизведении звука ошибки:", e)

def set_sound_enabled(value: bool):
    """Включает или выключает звук"""
    global sound_enabled
    sound_enabled = value
    if not value:
        stop_background_music()
    else:
        play_background_music()
