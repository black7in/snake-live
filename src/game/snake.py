from collections import deque
from enum import Enum
from .constants import COLS, ROWS


class Direction(Enum):
    UP    = (0, -1)
    DOWN  = (0,  1)
    LEFT  = (-1, 0)
    RIGHT = (1,  0)


OPPOSITES = {
    Direction.UP:    Direction.DOWN,
    Direction.DOWN:  Direction.UP,
    Direction.LEFT:  Direction.RIGHT,
    Direction.RIGHT: Direction.LEFT,
}


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        cx, cy = COLS // 2, ROWS // 2
        self.body      = deque([(cx, cy), (cx, cy + 1), (cx, cy + 2)])
        self.direction = Direction.UP
        self._next_dir = Direction.UP
        self._grow     = False
        self.score     = 0
        self.alive     = True

    def set_direction(self, direction: Direction):
        if direction != OPPOSITES[self.direction]:
            self._next_dir = direction

    def move(self):
        self.direction = self._next_dir
        hx, hy = self.body[0]
        dx, dy = self.direction.value
        new_head = (hx + dx, hy + dy)

        if not (0 <= new_head[0] < COLS and 0 <= new_head[1] < ROWS):
            self.alive = False
            return

        # Quitar cola ANTES de comprobar colisión: mover a donde está la cola es válido
        # (la cola se va en el mismo tick que entra la cabeza)
        if not self._grow:
            self.body.pop()
        else:
            self._grow = False

        if new_head in self.body:
            self.alive = False
            return

        self.body.appendleft(new_head)

    def grow(self):
        self._grow  = True
        self.score += 10

    def shrink(self, n: int = 4):
        to_remove = min(n, max(0, len(self.body) - 3))
        for _ in range(to_remove):
            self.body.pop()

    @property
    def head(self):
        return self.body[0]
