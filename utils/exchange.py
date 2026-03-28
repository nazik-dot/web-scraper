from exceptions.currency_not_found_exception import CurrencyNotFoundException
exchange_rates = {
    'USD': 1.0,
    'EUR': 0.85,
    'UAH': 43.27
}
def get_available_currencies() -> set:
	return exchange_rates.keys()
def exchange_to_usd(amount: float, currency: str) -> float:
	if exchange_rates.get(currency) is None:
		raise CurrencyNotFoundException(currency)
	return amount * exchange_rates[currency]