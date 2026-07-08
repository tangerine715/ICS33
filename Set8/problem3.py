class LimitedString:
    def __init__(self, maximum, can_delete = True):
        if (type(maximum) is not int) or maximum<=0:
            raise ValueError('invalid maximum length, must be non-negative integer')
        self._can_delete = can_delete
        self._max = maximum
        self._attr_name = None
        self._value = None

    def __delete__(self, obj):
        if not self._can_delete:
            raise AttributeError('you dare delete me?!')
        else:
            self._value = None

    def __set__(self, obj, value):
        if type(value) is not str:
            raise ValueError('value is not a string')
        elif len(value)>self._max:
            raise ValueError('value exceeds maximum length')
        else:
            self._value = value
            obj.__dict__[self._attr_name] = value

    def __get__(self, obj, objtype = None):
        if obj is not None:
            if self._value is not None:
                return self._value
            else:
                raise AttributeError('Attribute does not exist')
        else:
            return self

    def __set_name__(self, cls, name):
        self._attr_name = name