#  Closure Function

def func_1(num):
    def func_2(x):
        return x ** num
    return func_2


sqr = func_1(2)
cube = func_1(3)

print(sqr(4))
print(cube(4))