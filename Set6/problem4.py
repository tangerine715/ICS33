def make_repeater(f, count):
    def repeat_call(n):
        for _ in range(count):
            n = f(n)
        return n
    return repeat_call