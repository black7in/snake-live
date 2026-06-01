import heapq
from game.constants import COLS, ROWS
from game.snake import Direction
from game.food import FoodType


def _astar_timed(start, goal, body: list):
    """A* consciente del tiempo: body[i] se libera despues de (n-i) pasos."""
    if start == goal:
        return []
    n = len(body)
    # free_at[pos] = paso en el que esa celda queda libre
    free_at = {}
    for i, pos in enumerate(body):
        ft = n - i
        if pos not in free_at or ft < free_at[pos]:
            free_at[pos] = ft

    counter  = 0
    open_set = [(0, counter, start)]
    came_from = {}
    g_score   = {start: 0}
    visited   = set()

    while open_set:
        _, _, cur = heapq.heappop(open_set)
        if cur in visited:
            continue
        visited.add(cur)
        t = g_score[cur]
        if cur == goal:
            path = []
            while cur in came_from:
                prev, d = came_from[cur]
                path.append(d)
                cur = prev
            path.reverse()
            return path

        x, y = cur
        for d in Direction:
            dx, dy = d.value
            nb = (x + dx, y + dy)
            if not (0 <= nb[0] < COLS and 0 <= nb[1] < ROWS):
                continue
            # bloqueado si aun no se habra liberado cuando lleguemos (t+1)
            if free_at.get(nb, 0) > t + 1:
                continue
            ng = t + 1
            if ng < g_score.get(nb, 10 ** 9):
                g_score[nb] = ng
                counter += 1
                h = abs(nb[0] - goal[0]) + abs(nb[1] - goal[1])
                heapq.heappush(open_set, (ng + h, counter, nb))
                came_from[nb] = (cur, d)
    return None


def _simulate_eat(body: list, path: list, food_type: FoodType) -> list:
    """Simula recorrer path y comer al final. HEART encoge 4 tras crecer."""
    body = list(body)
    for i, d in enumerate(path):
        hx, hy = body[0]
        dx, dy = d.value
        body.insert(0, (hx + dx, hy + dy))
        if i < len(path) - 1:
            body.pop()

    if food_type == FoodType.HEART:
        to_remove = min(4, max(0, len(body) - 3))
        for _ in range(to_remove):
            body.pop()
    return body


def _simulate_step(body: list, direction: Direction) -> list:
    """Simula un paso sin comer."""
    hx, hy = body[0]
    dx, dy = direction.value
    return [(hx + dx, hy + dy)] + body[:-1]



def _is_safe(body: list) -> bool:
    """Seguro si la cabeza puede alcanzar la cola considerando que el cuerpo se va liberando."""
    return _astar_timed(body[0], body[-1], body) is not None


class Bot:
    def next_direction(self, snake, food) -> Direction:
        head = snake.head
        body = list(snake.body)
        tail = body[-1]

        # ── 1. Ir a la comida si despues aun se puede escapar ────────────────
        path_to_food = _astar_timed(head, food.pos, body)
        if path_to_food:
            sim_body = _simulate_eat(body, path_to_food, food.food_type)
            if _is_safe(sim_body):
                return path_to_food[0]

        # ── 2. Perseguir la cola, verificar que el primer paso sea seguro ────
        path_to_tail = _astar_timed(head, tail, body)
        if path_to_tail:
            sim_body = _simulate_step(body, path_to_tail[0])
            if _is_safe(sim_body):
                return path_to_tail[0]

        # ── 3. Emergencia: preferir movimientos que mantengan acceso a la cola ──
        hx, hy = head
        blocked = set(body)
        best_d, best_score = None, -1
        for d in Direction:
            dx, dy = d.value
            nb = (hx + dx, hy + dy)
            if not (0 <= nb[0] < COLS and 0 <= nb[1] < ROWS) or nb in blocked:
                continue

            sim_body     = _simulate_step(body, d)
            reaches_tail = _astar_timed(sim_body[0], sim_body[-1], sim_body) is not None
            score        = 1 if reaches_tail else 0

            if score > best_score:
                best_score, best_d = score, d

        return best_d or snake.direction
