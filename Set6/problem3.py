def sequential_search(c, key):
    try:
        it = iter(c)
        if next(it) == key:
            return True
        return sequential_search(it, key)
    except StopIteration:
        return False

assert(sequential_search([1,2,3,4],3)==True)
assert(sequential_search([1,2,3,4],5)==False)
assert(sequential_search([],5)==False)

# O(n)

# O(n)

# If Python performed tail call elimination, the
# amount of memory used would decrease to O(1) since the new iterator
# would not have to be stored with each call

def binary_search(c:list, key):
    #change c type after
    if len(c)==0:
        return False
    mid = int(len(c)/2)
    if c[mid]==key:
        return True
    elif c[mid]>key:
        return binary_search(c[:mid], key)
    else:
        return binary_search(c[mid+1:], key)

assert(binary_search([1,2,3,4], 3)==True)
assert(binary_search([1,2,3,4], 1)==True)
assert(binary_search([1,2,3,4], 4)==True)

assert(binary_search([1,2,3,4],5)==False)

assert(binary_search([1,2,3,4,5], 3)==True)
assert(binary_search([1,2,3,4,5], 1)==True)
assert(binary_search([1,2,3,4,5], 5)==True)

assert(binary_search([1,2,3,4,5],6)==False)

assert(binary_search([],5)==False)
assert(binary_search([5],5)==True)
assert(binary_search([4],5)==False)


# O(log(n))

# O(log(n))

# If Python performed tail call elimination, the
# amount of memory used would decrease to O(1) since the
# function would not need to store the previously called sublists
