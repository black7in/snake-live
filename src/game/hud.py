import pygame
from .constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT,
    HUD_HEIGHT, FOOTER_HEIGHT, GAME_AREA_TOP, GAME_AREA_HEIGHT,
    DARK_BG, GREEN_HEAD, RED, WHITE, GRAY, SCALE,
)


class HUD:
    def load_fonts(self):
        self.font_xl  = pygame.font.SysFont("monospace", int(52 * SCALE), bold=True)
        self.font_md  = pygame.font.SysFont("monospace", int(28 * SCALE), bold=True)
        self.font_sm  = pygame.font.SysFont("monospace", int(20 * SCALE))

    def draw(self, surface: pygame.Surface, score: int, speed: int):
        pygame.draw.rect(surface, DARK_BG, (0, 0, WINDOW_WIDTH, HUD_HEIGHT))
        pygame.draw.line(surface, GREEN_HEAD, (0, HUD_HEIGHT - 1), (WINDOW_WIDTH, HUD_HEIGHT - 1), 2)

        lbl_score = self.font_sm.render("SCORE", True, GRAY)
        val_score = self.font_xl.render(str(score).zfill(6), True, GREEN_HEAD)
        surface.blit(lbl_score, (int(40 * SCALE), int(28 * SCALE)))
        surface.blit(val_score, (int(40 * SCALE), int(58 * SCALE)))

        lbl_speed = self.font_sm.render("SPEED", True, GRAY)
        val_speed = self.font_md.render(f"{speed} FPS", True, GREEN_HEAD)
        surface.blit(lbl_speed, (int(460 * SCALE), int(28 * SCALE)))
        surface.blit(val_speed, (int(460 * SCALE), int(62 * SCALE)))

    def draw_footer(self, surface: pygame.Surface, effect_text: str = ""):
        fy = GAME_AREA_TOP + GAME_AREA_HEIGHT
        pygame.draw.rect(surface, DARK_BG, (0, fy, WINDOW_WIDTH, FOOTER_HEIGHT))
        pygame.draw.line(surface, GREEN_HEAD, (0, fy), (WINDOW_WIDTH, fy), 2)

        if effect_text:
            label = self.font_md.render(effect_text, True, WHITE)
        else:
            label = self.font_sm.render("SNAKE BOT LIVE", True, GRAY)
        surface.blit(label, (WINDOW_WIDTH // 2 - label.get_width() // 2, fy + int(38 * SCALE)))

    def draw_pause(self, surface: pygame.Surface):
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        surface.blit(overlay, (0, 0))

        t = self.font_xl.render("PAUSED", True, (255, 200, 50))
        surface.blit(t, (WINDOW_WIDTH // 2 - t.get_width() // 2, WINDOW_HEIGHT // 2 - t.get_height() // 2))

    def draw_game_over(self, surface: pygame.Surface, score: int):
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 190))
        surface.blit(overlay, (0, 0))

        cx = WINDOW_WIDTH // 2
        cy = WINDOW_HEIGHT // 2

        t1 = self.font_xl.render("GAME OVER", True, RED)
        t2 = self.font_md.render(f"Score: {score}", True, WHITE)
        t3 = self.font_sm.render("Reiniciando...", True, GRAY)

        surface.blit(t1, (cx - t1.get_width() // 2, cy - 90))
        surface.blit(t2, (cx - t2.get_width() // 2, cy + 10))
        surface.blit(t3, (cx - t3.get_width() // 2, cy + 80))
