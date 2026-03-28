class TransactionNotFoundException(Exception):
    def __init__(self, transaction_id):
        super().__init__(f"Transaction no found by {transaction_id} id.")