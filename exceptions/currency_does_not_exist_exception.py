class CurrencyDoesNotExistException(Exception):
    def __init__(self, currency: str):
        super().__init__(f"{currency} does not exist in wallets! Try again later!")