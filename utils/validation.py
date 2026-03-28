class InvalidInputException(Exception):
    def __init__(self, message = "Invalid Input Exception"):
        super().__init__(message)
class OutOfRangeException(Exception):
    def __init__(self, message = "Out Of Range Exception"):
        super().__init__(message)
def get_user_input(prompt: str, min_value=None, max_value=None, repeat=True):
    if repeat:
        while True:
            try: return get_validated_user_input(prompt, min_value, max_value)
            except ValueError:
                print("Error: You need to input a number")
            except OutOfRangeException as er:
                print(f"Error: {er}")
def get_validated_user_input(prompt: str, min_value=None, max_value=None):
    value = float(input(prompt))
    if min_value is not None and value < min_value:
        raise OutOfRangeException()
    elif max_value is not None and value > max_value:
        raise OutOfRangeException()
    return value