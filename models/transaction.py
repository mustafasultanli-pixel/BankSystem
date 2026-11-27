from dataclasses import dataclass

@dataclass
class Transaction:
    transactionID: int
    transactionType: str
    amount: float
    accountNumber: str

transaction = Transaction(
    1,
    "Deposit",
    3000,
    "AZ101"
)

print(transaction)