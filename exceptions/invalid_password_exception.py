class InvalidPasswordException(Exception):
    def __init__(self, password):
        super().__init__(f"{password} is invalid.")