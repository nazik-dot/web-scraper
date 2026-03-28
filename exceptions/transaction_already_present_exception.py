class TransactionAlreadyPresentException(Exception):
    def __init__(self, tarnsaction_id: str):
        super().__init__(f"Transaction id {tarnsaction_id} is already taken!")