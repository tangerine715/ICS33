class Pie:
    def __init__(self, slices, size):
        self._slices, self._size = slices, size

    def get_slices(self):
        return self._slices

    def get_size(self):
        return self._size

    def __eq__(self, other):
        if isinstance(other, Pie):
            return (self.get_slices(), self.get_size()) == (other.get_slices(), other.get_size())
        return False

class ApplePie(Pie):
    def __init__(self, slices, size, apple_type):
        super().__init__(slices, size)
        self._apple_type = apple_type

    def get_apple_type(self):
        return self._apple_type

    def __eq__(self, other):
        if isinstance(other, ApplePie):
            return super().__eq__(other) and self.get_apple_type() == other.get_apple_type()
        return False