from math import sqrt

from _modules.types.Coordinate import Coordinate
radius = 9 #should be even number



borders: list[Coordinate] = []

def circle():
    start_point: float = -radius / 2
    borders_function = lambda x: sqrt(radius - x**2)
    def upper_half(x) -> float:
        result = borders_function(x)
        return result
    def lower_half(x) -> float:
        result = -borders_function(x)
        return result