import random
from games.base import Game
from utils import get_int


class DiceGame:
    name = "Dice"


    def play(self, storage):
        print("--- Dice ---")
        bet = get_int("Ставка: ", 1, storage.balance)
        player = random.randint(1, 6)
        casino = random.randint(1, 6)


        print(f"Вы: {player}, Казино: {casino}")


        if player > casino:
            print("Вы выиграли!")
            storage.win(bet)
        elif player < casino:
            print("Вы проиграли")
            storage.lose(bet)
        else:
            print("Ничья")