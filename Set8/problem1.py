class ClassyClass:
    def __init__(self, f):
        self.f = f
    def __get__(self, obj, cls):
        def execute(*thingies, **thinkies):
            return self.f(cls, *thingies, **thinkies)
        return execute
    
def class_method(f):
    return ClassyClass(f)

# class Thing:
#     @class_method
#     def foo(cls, x, y):
#         return (cls.__name__, x + y)
#
# # print(Thing().foo(11, 7))
# # print(Thing.foo(11, 7))