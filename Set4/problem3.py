def my_func():
   count = 5
   while count<10:
       count = count+1
       yield count

class MyFun:
    def __init__(self):
        pass

    def __iter__(self):
        count = 5
        while count < 10:
            count = count + 1
            yield count


print(list(my_func()))