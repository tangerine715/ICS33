def partially_call(f, *args, **kwargs):
    def complete(*remaining_args, **remaining_kwargs):
        return f(*args, *remaining_args, **(kwargs | remaining_kwargs))
    return complete


# def multiply(n, m):
#     return n * m
#
# multiply_by_three = partially_call(multiply, 3)
# multiply_by_three(8)
# multiply_by_three_kw = partially_call(multiply, m = 3)
# multiply_by_three_kw(n = 8)
# multiply_by_three_kw(8)
# multiply_by_three_kw(n = 8, m = 4)
# argless_multiply = partially_call(multiply, 3, 8)
# argless_multiply()
# argless_multiply(3)
# invalid_multiply = partially_call(multiply, q = 5)
# invalid_multiply(n = 3, m = 7)
