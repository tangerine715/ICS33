# This should succeed quietly, because the conversion of 'Boo' to an integer
# fails with a ValueError, as we expected.
with should_raise(ValueError):
    int('Boo')

# An exception of your custom type should be raised, since the context will
# not have been exited because no exception was raised.
with should_raise(IndexError):
    x = [1, 2, 3]
    x[0]

# An exception of your custom type should be raised, since the context will
# not have been exited because an exception other than ValueError was raised.
with should_raise(ValueError):
    x = [1, 2, 3]
    x[10]          # Raises an IndexError, rather than a ValueError
