import sys
import pygame
from game.constants import WINDOW_WIDTH, WINDOW_HEIGHT, BLACK, BASE_FPS
from game.snake import Snake, Direction
from game.board import Board
from game.food import FoodType
from game.hud import HUD
from game.sounds import Sounds
from bot.pathfinder import Bot

GAME_OVER_MS = 2500
MAX_FPS      = 60


def make_game():
    snake = Snake()
    board = Board()
    board.spawn_food(snake.body)
    return snake, board


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Snake TikTok Live")
    clock = pygame.time.Clock()

    hud = HUD()
    hud.load_fonts()

    sfx = Sounds()
    sfx.load()

    snake, board = make_game()
    bot          = Bot()
    speed        = BASE_FPS
    game_over_at = None
    effect_until = 0
    effect_text  = ""

    while True:
        now = pygame.time.get_ticks()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        if snake.alive:
            snake.set_direction(bot.next_direction(snake, board.food))
            snake.move()

            if snake.head == board.food.pos:
                food_type = board.food.food_type
                snake.grow()
                sfx.play_eat(food_type)

                match food_type:
                    case FoodType.HEART:
                        snake.shrink(4)
                        effect_text  = "SHRINK -4"
                        effect_until = now + 1500
                    case FoodType.APPLE:
                        speed        = min(speed + 1, MAX_FPS)
                        effect_text  = f"SPEED UP! {speed} FPS"
                        effect_until = now + 1500
                    case FoodType.ROSE:
                        effect_text  = "+10 pts"
                        effect_until = now + 1000

                board.spawn_food(snake.body)

        else:
            if game_over_at is None:
                game_over_at = now
                sfx.play_game_over()
            elif now - game_over_at >= GAME_OVER_MS:
                snake, board = make_game()
                bot          = Bot()
                speed        = BASE_FPS
                game_over_at = None
                effect_text  = ""

        active_effect = effect_text if now < effect_until else ""

        screen.fill(BLACK)
        board.draw(screen, snake)
        hud.draw(screen, snake.score, speed)
        hud.draw_footer(screen, active_effect)

        if not snake.alive:
            hud.draw_game_over(screen, snake.score)

        pygame.display.flip()
        clock.tick(speed)


if __name__ == "__main__":
    main()
