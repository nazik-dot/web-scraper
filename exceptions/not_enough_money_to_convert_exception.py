class NotEnoughMoneyToConvertException(Exception):
    def __init__(self, amount):
        super().__init__(f"{amount} is not enough to convert it to currency you've chosen! Try again later!")