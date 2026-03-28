from exceptions.not_enough_money_to_convert_exception import NotEnoughMoneyToConvertException
from exceptions.currency_does_not_exist_exception import CurrencyDoesNotExistException
wallets = {
    "UAH" : 0,
    "USD" : 0,
    "EUR" : 0
}
rates = {
    "UAH-USD" : 43.4,
    "UAH-EUR": 50.2,
    "USD-UAH": 0.0235,
    "EUR-UAH": 0.02,
    "USD-EUR": 0.85,
    "EUR-USD": 1.18
}
rates_updated = {
    ""
}
def add_wallet(currency, balance):
    currency = currency.upper()
    if currency in wallets:
        wallets[currency] += balance
    else:
        wallets[currency] = balance
        for i in wallets.keys():
            for j in wallets.keys():
                if i == j and f"{i}-{j}" in rates:
                    continue
                rate = i + "-" + j
                value = input(f"Enter a currency {rate}: ")
                add_rates(rate, value)
def add_rates(rate, value):
    rates[rate] = value
def convert_currency(from_currency, to_currency, amount):
    if amount > wallets[from_currency]:
        raise NotEnoughMoneyToConvertException(amount)
    if from_currency not in wallets:
        raise CurrencyDoesNotExistException(from_currency)
    if to_currency not in wallets:
        raise CurrencyDoesNotExistException(to_currency)
    rate_key = f"{from_currency}-{to_currency}"
    if rate_key not in rates:
        print("You can't convert your currency.")
        return
    rate = rates[rate_key]
    wallets[to_currency] = wallets[from_currency] * amount * rate
    wallets[from_currency] -= amount
def display_wallets():
    for wallet, balance in wallets.items():
        print(f"- {wallet}: {balance}")