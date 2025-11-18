import random
from config import MAX_ATTEMPTS, MAX_NUMBER, MIN_NUMBER

class GuessNumber:

    def __init__(self):
        self.rand_number = None
        self.attemps_left = 10
        self.reset_game()

    def reset_game(self):
        self.rand_number = random.randint(MIN_NUMBER,MAX_NUMBER)
        self.attemps_left = MAX_ATTEMPTS

    def check_number(self, guess):
        #Преобразование в число
        try:
            guess_int = int(guess)
        except (ValueError, TypeError):
            return "Введите целое число без всего лишнего!!!"
        
        #Проверка на попадание в диапазон
        if guess_int < MIN_NUMBER or guess_int > MAX_NUMBER:
            return f"Введите число в диапазоне от {MIN_NUMBER} до {MAX_NUMBER}"
        
        if self.attemps_left <= 0:
            return "Попытки закончились! Начните новую игру"
        
        self.attemps_left -= 1

        if guess_int < self.rand_number:
            return "Загаданное число больше"
        elif guess_int > self.rand_number:
            return "Загаданное число меньше"
        else:
            return f"Поздравляем, вы отгадали число {self.rand_number}"
