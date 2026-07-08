from typing import Generator
import time

def cartesian_product(*itery):
    if len(itery)==0:
        yield ()
    else:
        for item in itery[0]:
            for other_items in cartesian_product(*itery[1:]):
                yield item, *other_items

N = 7
t1 = time.time()
x = list(cartesian_product(*[range(N)]*N))
t2 = time.time()
print(t2-t1)