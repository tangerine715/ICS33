class GenericIterator:
    def __init__(self, s:str):
        self._stringy = s
        self._start = 0
        self._length = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self._length > len(self._stringy):
            raise StopIteration
        cur_string = self._stringy[self._start:self._start+self._length]
        self._start += 1
        if self._start + self._length > len(self._stringy):
            self._length += 1
            self._start = 0
        return cur_string


def all_substrings(s:str) -> GenericIterator:
    return GenericIterator(s)
