class HashableByAttributes:
    def __hash__(self):
        hash_li = []
        for item in self.__dict__.items():
            try:
                hash_li.append(hash(item[1]))
            except TypeError:
                pass
        return hash(tuple(hash_li))

class HashBrowns(HashableByAttributes):
    def __init__(self, oil_type:str, fried_lvl:int):
        self._oil = oil_type
        self._fried_lvl = fried_lvl

class Omelet(HashableByAttributes):
    def __init__(self, egg_type:str, toppings:list[str], style:str):
        self._egg_type = egg_type
        self._toppings = toppings
        self._style = style