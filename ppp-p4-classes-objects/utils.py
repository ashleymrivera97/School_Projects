class InvalidArgumentError(Exception):
    def __init__(self, arg, msg):
        super().__init__(
            f'The `{arg}` (type `{type(arg)}`) is invalid. {msg}')

def validate_positive_number(number):

    if (isinstance(number, int) or isinstance(number, float)) and number > 0:
        return None
    
    else:
        msg = f"Must be positive number and only the following types are allowed: <class 'int'>, <class 'float'>"
        raise InvalidArgumentError(number, msg)
    
    
def validate_non_empty_string(string):
    
    if type(string) == str and len(string) > 0:
        return None
    
    else:
        msg = f'The argument must be a non-empty string.'
        raise InvalidArgumentError(string, msg)
    
