import random
from games.base import Game
from utils import get_int


class BlackjackGame:
    name = "Blackjack"

    def hand_value(self, hand):
        return sum(hand)

    def play(self, storage):
        print("--- Blackjack ---")
        bet = get_int("Ставка: ", 1, storage.balance)

        player = [random.randint(2, 11), random.randint(2, 11)]
        dealer = [random.randint(2, 11), random.randint(2, 11)]

        while True:
            print(f"Ваши карты: {player} (={self.hand_value(player)})")
            if self.hand_value(player) > 21:
                print("Перебор")
                storage.lose(bet)
                return


            move = get_int("1. Взять 0. Стоп: ", 0, 1)
            if move == 0:
                break
            player.append(random.randint(2, 11))


        print(f"Карты дилера: {dealer} (={self.hand_value(dealer)})")
        while self.hand_value(dealer) < 17:
            dealer.append(random.randint(2, 11))


        p, d = self.hand_value(player), self.hand_value(dealer)
        print(f"Итог: вы {p}, дилер {d}")


        if d > 21 or p > d:
            print("Вы выиграли")
            storage.win(bet)
        elif p < d:
            print("Вы проиграли")
            storage.lose(bet)
        else:
            print("Ничья")