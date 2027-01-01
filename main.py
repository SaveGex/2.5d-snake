from math import sqrt
from time import sleep

from Symbols.Encounter import Encounter


radius = 3
accuracy = 0.5
encounter = Encounter(charCollection=list("-~cfb0&@"))
ramp = encounter.getSymbolsRamp()

def is_inside(x, y, r) -> bool:
    return x**2 + y**2 <= r**2

def frange(start, stop, step):
    n = 0
    while start + n * step <= stop:
        yield start + n * step
        n += 1

def brightness(x,y,r) -> str:
    z = sqrt(r**2 - x**2 - y**2)
    b = z/r
    index = int(b*(len(ramp)-1))
    return ramp[index]

while True:
    for x in frange(-radius, radius, accuracy):
        for y in frange(-radius, radius, accuracy/2):
            print(f"{brightness(x,y,radius) if is_inside(x, y, radius) else ' '}",end='')
        print(end='\n')

    sleep(5)

