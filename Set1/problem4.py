class WrongError(Exception):
    def __init__(self, expected, got) -> None:
        self._expected = expected
        self._received = got

    def __str__(self):
        return ('Expected ' + self._expected + ' to be raised, but instead got ' +
                self._received)

class ErrorChecker:
    def __init__(self, ex:Exception):
        self.val = ex.__name__

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, exc_traceback):
        if exc_type is not None:
            if not (exc_type.__name__ == self.val):
                raise WrongError(self.val, exc_type.__name__) from None
            else:
                return True
        else:
            raise WrongError(self.val, 'None') from None

def should_raise(ex:Exception):
    return ErrorChecker(ex)