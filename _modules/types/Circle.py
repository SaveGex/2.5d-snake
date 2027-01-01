from collections.abc import Callable
from dataclasses import dataclass
from math import sqrt
from typing import Any

from _modules.types.Coordinate import Coordinates

@dataclass
class Circle:
    radius = 3 #should be even number
    """The step to calculate circle(the map) borders

    Returns:
        _type_: _description_
    """
    accuracy:float = 0.5
    borders: list[Coordinates] = []

    def __init__(self, name: str, bases: tuple[type, ...], dict: dict[str, Any], /, **kwds: Any) -> None:
        self.borders = self._circle()

    def _circle(self) -> list[Coordinates]:
        start_point: float = -self.radius
        end_point: float = self.radius
        borders_function: Callable[[float], float] = lambda x: sqrt(self.radius**2 - x**2)
        calculated_borders: list[Coordinates] = []

        def upper_half(x) -> float:
            result = borders_function(x)
            return result

        def lower_half(x) -> float:
            result = -borders_function(x)
            return result

        x = start_point

        while x < end_point:
            
            x += self.accuracy

        return calculated_borders