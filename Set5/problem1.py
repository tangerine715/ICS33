class MultipleSequence:
    def __init__(self, length, multiplier=None, /):
        if length<0:
            raise ValueError('Length is negative.')
        self._length = length
        if multiplier is None:
            self._mult = 1
        else:
            self._mult = multiplier
        self._cur = -1

    def __len__(self):
        return self._length

    def __iter__(self):
        for i in range(self._length):
            yield i*self._mult

    def __contains__(self, item):
        if type(item)!=int and type(item)!=float:
            return False
        elif self._mult!=0:
            return ((item % self._mult) == 0) and (0 <= (item / self._mult) < self._length)
        else:
            return self._length!=0 and item==0

    def __getitem__(self, index):
        if index<0:
            index = self._length + index
        if index<0 or index>=self._length:
            raise IndexError(f'Element of index {index} out of bounds for '
                             f'Collection of length {self._length}')
        return index*self._mult

    def __repr__(self):
        if self._mult!=1:
            return f'MultipleSequence({self._length},{self._mult})'
        else:
            return f'MultipleSequence({self._length})'