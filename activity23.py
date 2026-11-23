def aking_pagbati(name):
    pangalan = "pogi, sige na, " + name
    return pangalan
print(aking_pagbati("roi"))
print(aking_pagbati("aj"))

def numero(numbers):
    fact = 1
    for x in range(numbers, 0, -1):
        fact *= x
    return fact
print("output", numero(5))


def box(karton):
    for x in range(karton+1):
        if x == 0 or y == 0 or x == karton or y == karton:
            print(y, end= " ")
        else:
            print(" ", end= " ")
        print()
