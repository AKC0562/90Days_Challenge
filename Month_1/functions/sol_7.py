#7. Function with *args => sum of givem n number (handlling unkhown number of agrs)

def sum_all(*args):
    print(args)
    return sum(args)


print(sum_all(2,3,4,5,6,7))