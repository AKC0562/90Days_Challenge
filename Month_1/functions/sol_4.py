# 4. function returning multiple values => find circumference and area from radius

import math

r = int(input("Enter thr radius of circle: "))

def a_c(r):
    area = math.pi * r * r
    circumference = 2 * math.pi * r
    return area , circumference

Area , circumference = a_c(r)

print(f"The area of the circle with radius {r} is {round(Area)} and circumference is {round(circumference)}")