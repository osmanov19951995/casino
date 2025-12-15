from games.dice import DiceGame
from games.slots import SlotsGame
from games.blackjack import BlackjackGame
from storage import Storage
from utils import get_int


def main():
    storage = Storage()
    games = [DiceGame(), SlotsGame(), BlackjackGame()]

    while True:
        print("\n=== CASINO ===")
        print(f"Баланс: {storage.balance}")

        for i, game in enumerate(games, start=1):
            print(f"{i}. {game.name}")
        print("0. Выход")


        choice = get_int("Выбор: ", 0, len(games))
        if choice == 0:
            print("Выход из казино")
            break


        games[choice - 1].play(storage)


if __name__ == "__main__":
    main()