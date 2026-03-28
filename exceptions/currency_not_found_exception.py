class CurrencyNotFoundException(Exception):
    def __init__(self, currency):
        super().__init__(f"{currency} wasn't found.")