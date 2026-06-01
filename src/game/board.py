import random
import pygame
from .constants import (
    COLS, ROWS, CELL_SIZE,
    GAME_AREA_TOP, GAME_AREA_WIDTH, GAME_AREA_HEIGHT,
    BLACK, GRID_COLOR, GREEN_HEAD, GREEN_BODY,
    TONGUE_COLOR, EYE_WHITE, EYE_PUPIL,
)
from .food import Food, FoodType, random_food_type

# ── Colores de comida ─────────────────────────────────────────────────────────
APPLE_RED    = (210, 30,  30)
APPLE_SHINE  = (255, 120, 120)
APPLE_LEAF   = (30,  160, 30)
APPLE_STEM   = (101, 67,  33)

ROSE_OUTER   = (255, 105, 180)
ROSE_CENTER  = (210,  40, 110)
ROSE_STEM    = (30,  140,  30)

HEART_RED    = (240,  30,  70)
HEART_SHINE  = (255, 160, 180)


class Board:
    def __init__(self):
        self.food: Food | None = None

    def spawn_food(self, snake_body):
        occupied = set(snake_body)
        while True:
            pos = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
            if pos not in occupied:
                self.food = Food(pos=pos, food_type=random_food_type())
                break

    # ── Apple ─────────────────────────────────────────────────────────────────

    def _draw_apple(self, surface: pygame.Surface, cx: int, cy: int):
        r = CELL_SIZE // 2 - max(2, CELL_SIZE // 10)
        pygame.draw.circle(surface, APPLE_RED, (cx, cy + max(1, CELL_SIZE // 20)), r)
        pygame.draw.circle(surface, APPLE_SHINE, (cx - r // 3, cy - r // 3), max(2, r // 3))

        stem_h   = max(3, CELL_SIZE // 7)
        stem_top = cy - r
        pygame.draw.line(surface, APPLE_STEM, (cx + 1, stem_top), (cx + 1, stem_top - stem_h), max(1, CELL_SIZE // 14))
        pygame.draw.ellipse(surface, APPLE_LEAF, (cx + 2, stem_top - stem_h, max(5, CELL_SIZE // 4), max(3, CELL_SIZE // 7)))

    # ── Rose ──────────────────────────────────────────────────────────────────

    def _draw_rose(self, surface: pygame.Surface, cx: int, cy: int):
        r       = CELL_SIZE // 2 - max(2, CELL_SIZE // 10)
        petal_r = max(3, r // 2)
        offset  = max(3, r * 2 // 5)

        for dx, dy in [(0, -offset), (0, offset), (-offset, 0), (offset, 0)]:
            pygame.draw.circle(surface, ROSE_OUTER, (cx + dx, cy + dy), petal_r)
        pygame.draw.circle(surface, ROSE_CENTER, (cx, cy), petal_r)

        stem_h   = max(3, CELL_SIZE // 7)
        stem_top = cy + r - 1
        pygame.draw.line(surface, ROSE_STEM, (cx, stem_top), (cx, stem_top + stem_h), max(1, CELL_SIZE // 14))

    # ── Heart ─────────────────────────────────────────────────────────────────

    def _draw_heart(self, surface: pygame.Surface, cx: int, cy: int):
        r       = CELL_SIZE // 2 - max(2, CELL_SIZE // 10)
        bump_r  = max(2, r * 2 // 5)
        bump_off = max(2, r // 2)
        top     = cy - bump_r // 2

        pygame.draw.circle(surface, HEART_RED, (cx - bump_off, top), bump_r)
        pygame.draw.circle(surface, HEART_RED, (cx + bump_off, top), bump_r)

        points = [
            (cx - r,       cy),
            (cx + r,       cy),
            (cx,           cy + r + bump_r // 2),
        ]
        pygame.draw.polygon(surface, HEART_RED, points)

        pygame.draw.circle(surface, HEART_SHINE, (cx - bump_off + 1, top - 1), max(1, bump_r // 3))

    # ── Dispatch ──────────────────────────────────────────────────────────────

    def _draw_food(self, surface: pygame.Surface):
        fx, fy = self.food.pos
        cx = fx * CELL_SIZE + CELL_SIZE // 2
        cy = GAME_AREA_TOP + fy * CELL_SIZE + CELL_SIZE // 2

        match self.food.food_type:
            case FoodType.APPLE: self._draw_apple(surface, cx, cy)
            case FoodType.ROSE:  self._draw_rose(surface,  cx, cy)
            case FoodType.HEART: self._draw_heart(surface, cx, cy)

    # ── Snake head ────────────────────────────────────────────────────────────

    def _draw_head(self, surface: pygame.Surface, sx: int, sy: int, direction):
        cs  = CELL_SIZE
        dx, dy = direction.value
        x = sx * cs + 1
        y = GAME_AREA_TOP + sy * cs + 1

        head_rect = pygame.Rect(x, y, cs - 2, cs - 2)
        pygame.draw.rect(surface, GREEN_HEAD, head_rect, border_radius=max(4, cs // 5))

        cx = x + cs // 2 - 1
        cy = y + cs // 2 - 1

        eye_r   = max(2, cs // 7)
        pupil_r = max(1, cs // 12)
        spread  = cs // 4

        if dx == 0:
            e1 = (cx - spread, cy + dy * spread // 2)
            e2 = (cx + spread, cy + dy * spread // 2)
        else:
            e1 = (cx + dx * spread // 2, cy - spread)
            e2 = (cx + dx * spread // 2, cy + spread)

        for ex, ey in (e1, e2):
            pygame.draw.circle(surface, EYE_WHITE, (ex, ey), eye_r)
            pygame.draw.circle(surface, EYE_PUPIL, (ex + dx, ey + dy), pupil_r)

        tongue_base = max(3, cs // 5)
        fork_len    = max(3, cs // 6)
        fork_spread = max(2, cs // 7)

        tx0 = cx + dx * (cs // 2 - 1)
        ty0 = cy + dy * (cs // 2 - 1)
        tx1 = tx0 + dx * tongue_base
        ty1 = ty0 + dy * tongue_base

        lw = max(1, cs // 16)
        pygame.draw.line(surface, TONGUE_COLOR, (tx0, ty0), (tx1, ty1), lw)
        if dx == 0:
            pygame.draw.line(surface, TONGUE_COLOR, (tx1, ty1), (tx1 - fork_spread, ty1 + dy * fork_len), lw)
            pygame.draw.line(surface, TONGUE_COLOR, (tx1, ty1), (tx1 + fork_spread, ty1 + dy * fork_len), lw)
        else:
            pygame.draw.line(surface, TONGUE_COLOR, (tx1, ty1), (tx1 + dx * fork_len, ty1 - fork_spread), lw)
            pygame.draw.line(surface, TONGUE_COLOR, (tx1, ty1), (tx1 + dx * fork_len, ty1 + fork_spread), lw)

    # ── Snake body ────────────────────────────────────────────────────────────

    def _draw_body(self, surface: pygame.Surface, body_list: list):
        if len(body_list) < 2:
            return
        cs = CELL_SIZE
        m  = max(1, cs // 20)
        r  = max(2, cs // 8)

        for sx, sy in body_list[1:]:
            rect = pygame.Rect(sx * cs + m, GAME_AREA_TOP + sy * cs + m, cs - m * 2, cs - m * 2)
            pygame.draw.rect(surface, GREEN_BODY, rect, border_radius=r)

    # ── Main draw ─────────────────────────────────────────────────────────────

    def draw(self, surface: pygame.Surface, snake):
        pygame.draw.rect(surface, BLACK, (0, GAME_AREA_TOP, GAME_AREA_WIDTH, GAME_AREA_HEIGHT))

        for x in range(0, GAME_AREA_WIDTH + 1, CELL_SIZE):
            pygame.draw.line(surface, GRID_COLOR, (x, GAME_AREA_TOP), (x, GAME_AREA_TOP + GAME_AREA_HEIGHT))
        for y in range(0, GAME_AREA_HEIGHT + 1, CELL_SIZE):
            pygame.draw.line(surface, GRID_COLOR, (0, GAME_AREA_TOP + y), (GAME_AREA_WIDTH, GAME_AREA_TOP + y))

        if self.food:
            self._draw_food(surface)

        body_list = list(snake.body)
        self._draw_body(surface, body_list)
        self._draw_head(surface, body_list[0][0], body_list[0][1], snake.direction)
