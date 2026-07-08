def multiples(count:int, multiple:int) -> list[int]:
    #deal with annotations later
    return [multiple*i for i in range(1,count+1)]

def with_non_zero_lengths(*thingys):
    return {x:len(x) for x in thingys if len(x)}

def make_diagonal(n:int):
    return [[None if x!=i else 'B' for x in range(n)] for i in range(n)]