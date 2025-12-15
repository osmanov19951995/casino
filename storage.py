class Storage:
    def __init__(self, balance: int = 1000):
        self.balance = balance


    def win(self, amount: int):
        self.balance += amount


    def lose(self, amount: int):
        self.balance -= amount


    def can_bet(self, amount: int) -> bool:
        return amount > 0 and amount <= self.balance