class Collection:
    def __init__(self, values):
        self._values = values

    def values(self):
        return self._values

    def __eq__(self, other):
        if type(other) is Collection:
            try:
                if len(self.values())!=len(other.values()):
                    return False
                else:
                    raise TypeError
            except TypeError:
                iter1 = iter(self._values)
                iter2 = iter(other.values())

                while True:
                    try:
                        item1 = next(iter1)
                    except StopIteration:
                        try:
                            next(iter2)
                            return False
                        except StopIteration:
                            return True
                    try:
                        if item1!=next(iter2):
                            return False
                    except StopIteration:
                        return False
        return False

    def __le__(self, other):
        if type(other) is Collection:
            try:
                if len(self.values())<len(other.values()):
                    return True
                elif len(self.values())>len(other.values()):
                    return False
                else:
                    raise TypeError
            except TypeError:
                iter1 = iter(self._values)
                iter2 = iter(other.values())

                less_or_equal = True

                while True:
                    try:
                        item1 = next(iter1)
                    except StopIteration:
                        try:
                            next(iter2)
                            return True
                        except StopIteration:
                            return less_or_equal
                    try:
                        if item1>next(iter2):
                            less_or_equal = False
                    except StopIteration:
                        return False
        else:
            return NotImplemented

    def __lt__(self, other):
        if type(other) is Collection:
            return self.__le__(other) and not self.__eq__(other)
        else:
            return NotImplemented