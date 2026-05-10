import os
import asyncio
import pygame

from settings import *
from snake import Snake
from food import Food


class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode(
            (WINDOW_WIDTH, WINDOW_HEIGHT)
        )
        pygame.display.set_caption("Modern Snake Game")

        self.clock = pygame.time.Clock()

        self.font = pygame.font.SysFont("Segoe UI", 28, bold=True)
        self.small_font = pygame.font.SysFont("Segoe UI", 20)

        self.snake = Snake()
        self.food = Food()

        self.score = 0
        self.high_score = self.load_high_score()
        self.game_over = False

    # -----------------------------
    # High Score
    # -----------------------------
    def load_high_score(self):
        if os.path.exists("highscore.txt"):
            try:
                with open("highscore.txt", "r") as file:
                    return int(file.read().strip() or 0)
            except Exception:
                return 0
        return 0

    def save_high_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            try:
                with open("highscore.txt", "w") as file:
                    file.write(str(self.high_score))
            except Exception:
                # Browser builds may not allow writing files.
                pass

    # -----------------------------
    # Game Logic
    # -----------------------------
    def update(self):
        if self.game_over:
            return

        self.snake.move()
        self.check_food_collision()
        self.check_fail()

    def check_food_collision(self):
        if self.snake.body[0] == self.food.position:
            self.snake.grow()
            self.food.randomize(self.snake.body)
            self.score += 1

    def check_fail(self):
        head = self.snake.body[0]

        if head.x < 0 or head.x >= GRID_WIDTH:
            self.end_game()
        elif head.y < 0 or head.y >= GRID_HEIGHT:
            self.end_game()
        elif self.snake.check_self_collision():
            self.end_game()

    def end_game(self):
        self.game_over = True
        self.save_high_score()

    def restart(self):
        self.snake.reset()
        self.food.randomize(self.snake.body)
        self.score = 0
        self.game_over = False

    # -----------------------------
    # Input Handling
    # -----------------------------
    def handle_key(self, key):
        from pygame.math import Vector2

        if self.game_over:
            if key == pygame.K_r:
                self.restart()
            return

        if key == pygame.K_UP and self.snake.direction.y != 1:
            self.snake.direction = Vector2(0, -1)

        elif key == pygame.K_DOWN and self.snake.direction.y != -1:
            self.snake.direction = Vector2(0, 1)

        elif key == pygame.K_LEFT and self.snake.direction.x != 1:
            self.snake.direction = Vector2(-1, 0)

        elif key == pygame.K_RIGHT and self.snake.direction.x != -1:
            self.snake.direction = Vector2(1, 0)

    # -----------------------------
    # Drawing
    # -----------------------------
    def draw(self):
        self.screen.fill(BACKGROUND)

        self.draw_hud()
        self.draw_grid()
        self.draw_food()
        self.draw_snake()

        if self.game_over:
            self.draw_game_over()

        pygame.display.flip()

    def draw_hud(self):
        pygame.draw.rect(
            self.screen,
            HUD_BG,
            (0, 0, WINDOW_WIDTH, 80)
        )

        score_text = self.font.render(
            f"Score: {self.score}",
            True,
            TEXT
        )

        high_text = self.small_font.render(
            f"High Score: {self.high_score}",
            True,
            ACCENT
        )

        self.screen.blit(score_text, (20, 18))
        self.screen.blit(high_text, (20, 48))

    def draw_grid(self):
        for x in range(GRID_WIDTH):
            for y in range(GRID_HEIGHT):
                rect = pygame.Rect(
                    x * CELL_SIZE,
                    y * CELL_SIZE + 80,
                    CELL_SIZE,
                    CELL_SIZE,
                )
                pygame.draw.rect(
                    self.screen,
                    GRID_COLOR,
                    rect,
                    1
                )

    def draw_snake(self):
        for i, block in enumerate(self.snake.body):
            rect = pygame.Rect(
                block.x * CELL_SIZE + 2,
                block.y * CELL_SIZE + 82,
                CELL_SIZE - 4,
                CELL_SIZE - 4,
            )

            color = ACCENT if i == 0 else (22, 163, 74)

            pygame.draw.rect(
                self.screen,
                color,
                rect,
                border_radius=8
            )

    def draw_food(self):
        rect = pygame.Rect(
            self.food.position.x * CELL_SIZE + 4,
            self.food.position.y * CELL_SIZE + 84,
            CELL_SIZE - 8,
            CELL_SIZE - 8,
        )

        pygame.draw.rect(
            self.screen,
            FOOD_COLOR,
            rect,
            border_radius=10
        )

    def draw_game_over(self):
        overlay = pygame.Surface(
            (WINDOW_WIDTH, WINDOW_HEIGHT),
            pygame.SRCALPHA
        )
        overlay.fill((0, 0, 0, 170))
        self.screen.blit(overlay, (0, 0))

        title = self.font.render(
            "Game Over",
            True,
            GAME_OVER
        )

        score_text = self.small_font.render(
            f"Final Score: {self.score}",
            True,
            TEXT
        )

        restart_text = self.small_font.render(
            "Press R to Restart",
            True,
            ACCENT
        )

        self.screen.blit(
            title,
            title.get_rect(
                center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 40)
            )
        )

        self.screen.blit(
            score_text,
            score_text.get_rect(
                center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
            )
        )

        self.screen.blit(
            restart_text,
            restart_text.get_rect(
                center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 40)
            )
        )

    # -----------------------------
    # Main Game Loop
    # -----------------------------
    async def run(self):
        MOVE_EVENT = pygame.USEREVENT
        pygame.time.set_timer(MOVE_EVENT, 100)

        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    self.handle_key(event.key)

                elif event.type == MOVE_EVENT:
                    self.update()

            self.draw()
            self.clock.tick(60)

            # Required for browser compatibility (Pygbag)
            await asyncio.sleep(0)

        pygame.quit()