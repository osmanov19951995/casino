import random
from games.base import Game
from utils import get_int




class SlotsGame:
    name = "Slots"
    SYMBOLS = ["🍒", "🍋", "🔔", "⭐"]


    def play(self, storage):
        print("--- Slots ---")
        bet = get_int("Ставка: ", 1, storage.balance)
        reels = [random.choice(self.SYMBOLS) for _ in range(3)]
        print(" ".join(reels))


        if len(set(reels)) == 1:
            win = bet * 3
            print(f"Джекпот! +{win}")
            storage.win(win)
        else:
            print("Проигрыш")
            storage.lose(bet)