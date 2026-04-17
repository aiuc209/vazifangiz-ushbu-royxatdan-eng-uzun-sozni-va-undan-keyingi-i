"""
Bank Hisob Raqami (BankAccount)
Auto-generated Solution
"""

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} so'm qoshildi. Joriy balans: {self.balance}")
        else:
            print("Kiritish summasi 0 dan katta bo'lishi kerak.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Xatolik: Yetarli mablag' yo'q!")
        elif amount <= 0:
            print("Yechish summasi 0 dan katta bo'lishi kerak.")
        else:
            self.balance -= amount
            print(f"{amount} so'm yechildi. Qoldik: {self.balance}")

if __name__ == "__main__":
    account = BankAccount("Ali Valiyev", 50000)
    account.deposit(20000)
    account.withdraw(100000)
    account.withdraw(15000)
