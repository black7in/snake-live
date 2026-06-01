import random
from enum import Enum
from dataclasses import dataclass


class FoodType(Enum):
    ROSE  = "rose"   # normal: +10 pts
    HEART = "heart"  # pausa el juego 2 segundos
    APPLE = "apple"  # velocidad +50%


_TYPES   = [FoodType.ROSE, FoodType.HEART, FoodType.APPLE]
_WEIGHTS = [0.70,           0.05,           0.25]


def random_food_type() -> FoodType:
    return random.choices(_TYPES, weights=_WEIGHTS, k=1)[0]


@dataclass
class Food:
    pos:       tuple
    food_type: FoodType
