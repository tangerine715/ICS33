def generate_range(start, stop=None,step=None,/):
    if stop is None:
        stop = start
        start = 0

    if step is None:
        step = 1

    if step == 0:
        raise ValueError('skissue')

    while start<stop:
        yield start #check
        start += step

# x = list(generate_range(0,5,2))
# print(x)

def no_fizz_without_buzz(notarg:int):
    cur = notarg
    while True:
        if (cur%3==0 and cur%5==0) or not (cur%3==0 or cur%5==0):
            yield cur
        cur += 1

# x = no_fizz_without_buzz(8)
# print(next(x))

# def cartesian_product(*args):
#     if len(args)==0:
#         return
#     else:
#         for item in args[0]:
#             if len(args[1:])==0:
#                 yield item,
#             else:
#                 for other_items in cartesian_product(*args[1:]):
#                     yield item, *other_items

def cartesian_product(*argys):
    def carting(*args):
        for item in args[0]:
            if len(args[1:])==0:
                yield item,
            else:
                for other_items in carting(*args[1:]):
                    yield item, *other_items
    if len(argys):
        return carting(*argys)
    return []

print(list(sorted(cartesian_product([1, 2, 3], [4, 5, 6]))))
print(list(sorted(cartesian_product([1, 1], [2, 2]))))
print(list(sorted(cartesian_product('BC', 'CD', 'DF'))))
print(list(cartesian_product()))

