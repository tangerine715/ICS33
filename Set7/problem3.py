import random

def cached(num):
    cache = {}
    def decorate(f):
        def run(*lichs, **thingys):
            try:
                return cache[*lichs, frozenset(sorted(thingys.items()))]
            except KeyError:
                if len(cache) == num:
                    cache.pop(random.choice(list(cache.keys())))
                cache[*lichs, frozenset(sorted(thingys.items()))] = f(*lichs, **thingys)
            except TypeError:
                pass
            return f(*lichs, **thingys)
        return run
    return decorate