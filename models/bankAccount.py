class BankAccount:
    bankName = "ABB"
    countOfUsers = 0

    def __init__(self, owner, accountNumber, balance=0):
        BankAccount.countOfUsers += 1
        self.transactions = []

    @staticmethod
    def validateAmount(amount):
        pass


    # def deposit(self):
    # def withdraw(self):
    # def showBalance(self)

    @classmethod
    def showAllAccountCount(cls,name):
        pass

