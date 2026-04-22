import pygame
import sys
import random


# ---------------------------
# Configuration
# ---------------------------
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 500
FPS = 60
WIN_SCORE = 5

WHITE = (240, 240, 240)
BLACK = (20, 20, 20)
GRAY = (90, 90, 90)
BLUE = (80, 170, 255)
RED = (255, 120, 120)
GREEN = (120, 255, 170)
YELLOW = (255, 220, 120)


# ---------------------------
# Paddle
# ---------------------------
class Paddle:
    def __init__(self, x: int, y: int, width: int = 14, height: int = 100, speed: int = 7):
        self.rect = pygame.Rect(x, y, width, height)
        self.speed = speed

    def move_up(self):
        self.rect.y -= self.speed
        if self.rect.top < 0:
            self.rect.top = 0

    def move_down(self):
        self.rect.y += self.speed
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

    def update_ai(self, ball_y: float, ball_speed_x: float):
        # AI only tracks when ball is moving toward it
        if ball_speed_x <= 0:
            return

        tolerance = 24
        paddle_center = self.rect.centery

        if paddle_center < ball_y - tolerance:
            self.move_down()
        elif paddle_center > ball_y + tolerance:
            self.move_up()

    def draw(self, surface):
        pygame.draw.rect(surface, WHITE, self.rect, border_radius=6)


# ---------------------------
# Ball
# ---------------------------
class Ball:
    def __init__(self, x: int, y: int, radius: int = 10):
        self.start_x = x
        self.start_y = y
        self.radius = radius
        self.x = float(x)
        self.y = float(y)
        self.speed_x = 5
        self.speed_y = 5

    @property
    def rect(self):
        return pygame.Rect(
            int(self.x - self.radius),
            int(self.y - self.radius),
            self.radius * 2,
            self.radius * 2,
        )

    def reset(self, direction: int = 1, randomize_y: bool = False):
        self.x = float(self.start_x)
        self.y = float(self.start_y)

        if randomize_y:
            self.y = float(random.randint(80, SCREEN_HEIGHT - 80))

        self.speed_x = 5 * direction
        self.speed_y = random.choice([-4, -3, 3, 4, 5])

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y

        # Prevent sticking on top/bottom walls
        if self.y - self.radius <= 0:
            self.y = self.radius
            self.speed_y *= -1

        if self.y + self.radius >= SCREEN_HEIGHT:
            self.y = SCREEN_HEIGHT - self.radius
            self.speed_y *= -1

    def draw(self, surface):
        pygame.draw.circle(surface, WHITE, (int(self.x), int(self.y)), self.radius)


# ---------------------------
# Game
# ---------------------------
class PongGame:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Pong")
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont("arial", 48, bold=True)
        self.big_font = pygame.font.SysFont("arial", 34, bold=True)
        self.score_font = pygame.font.SysFont("arial", 32, bold=True)
        self.info_font = pygame.font.SysFont("arial", 22)

        self.left_paddle = Paddle(30, SCREEN_HEIGHT // 2 - 50, speed=7)
        self.right_paddle = Paddle(SCREEN_WIDTH - 44, SCREEN_HEIGHT // 2 - 50, speed=5)

        self.balls = []
        self.left_score = 0
        self.right_score = 0
        self.winner = ""

        self.state = "start"  # start, playing, game_over
        self.double_ball_enabled = False

        self.create_balls()

    # -----------------------
    # Setup / Reset
    # -----------------------
    def create_balls(self):
        self.balls = [Ball(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.balls[0].reset(direction=random.choice([-1, 1]))

        if self.double_ball_enabled:
            second_ball = Ball(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
            second_ball.reset(direction=random.choice([-1, 1]), randomize_y=True)
            # make second ball slightly different
            second_ball.speed_y = random.choice([-6, -5, 5, 6])
            self.balls.append(second_ball)

    def reset_positions(self):
        self.left_paddle.rect.y = SCREEN_HEIGHT // 2 - self.left_paddle.rect.height // 2
        self.right_paddle.rect.y = SCREEN_HEIGHT // 2 - self.right_paddle.rect.height // 2
        self.create_balls()

    def start_game(self):
        self.left_score = 0
        self.right_score = 0
        self.winner = ""
        self.state = "playing"
        self.reset_positions()

    def reset_game(self):
        self.left_score = 0
        self.right_score = 0
        self.winner = ""
        self.state = "start"
        self.reset_positions()

    # -----------------------
    # Input / Events
    # -----------------------
    def handle_input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.left_paddle.move_up()
        if keys[pygame.K_s]:
            self.left_paddle.move_down()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

                if self.state == "start":
                    if event.key == pygame.K_SPACE:
                        self.start_game()
                    elif event.key == pygame.K_b:
                        self.double_ball_enabled = not self.double_ball_enabled
                        self.create_balls()

                elif self.state == "playing":
                    if event.key == pygame.K_r:
                        self.reset_game()
                    elif event.key == pygame.K_b:
                        self.double_ball_enabled = not self.double_ball_enabled
                        self.reset_positions()

                elif self.state == "game_over":
                    if event.key == pygame.K_SPACE:
                        self.start_game()
                    elif event.key == pygame.K_r:
                        self.reset_game()
                    elif event.key == pygame.K_b:
                        self.double_ball_enabled = not self.double_ball_enabled
                        self.reset_game()

    # -----------------------
    # Update
    # -----------------------
    def update(self):
        if self.state != "playing":
            return

        self.handle_input()

        # AI follows the ball that is closest and moving toward it
        target_ball = self.get_ai_target_ball()
        if target_ball is not None:
            self.right_paddle.update_ai(target_ball.y, target_ball.speed_x)

        for ball in self.balls[:]:
            ball.update()
            self.handle_ball_collisions(ball)
            self.check_ball_score(ball)

        if self.left_score >= WIN_SCORE:
            self.winner = "Player"
            self.state = "game_over"

        elif self.right_score >= WIN_SCORE:
            self.winner = "Computer"
            self.state = "game_over"

    def get_ai_target_ball(self):
        candidates = [ball for ball in self.balls if ball.speed_x > 0]
        if not candidates:
            return self.balls[0] if self.balls else None

        # target the closest ball approaching the AI paddle
        return min(candidates, key=lambda b: abs(self.right_paddle.rect.centerx - b.x))

    def handle_ball_collisions(self, ball: Ball):
        if ball.rect.colliderect(self.left_paddle.rect) and ball.speed_x < 0:
            ball.x = self.left_paddle.rect.right + ball.radius
            ball.speed_x *= -1
            self.add_ball_angle(ball, self.left_paddle)

        if ball.rect.colliderect(self.right_paddle.rect) and ball.speed_x > 0:
            ball.x = self.right_paddle.rect.left - ball.radius
            ball.speed_x *= -1
            self.add_ball_angle(ball, self.right_paddle)

    def add_ball_angle(self, ball: Ball, paddle: Paddle):
        offset = (ball.y - paddle.rect.centery) / (paddle.rect.height / 2)
        ball.speed_y = max(-7, min(7, offset * 6))

        if abs(ball.speed_x) < 10:
            ball.speed_x *= 1.05

    def check_ball_score(self, ball: Ball):
        if ball.x < 0:
            self.right_score += 1
            self.respawn_ball(ball, direction=-1)

        elif ball.x > SCREEN_WIDTH:
            self.left_score += 1
            self.respawn_ball(ball, direction=1)

    def respawn_ball(self, ball: Ball, direction: int):
        ball.reset(direction=direction, randomize_y=self.double_ball_enabled)

    # -----------------------
    # Drawing
    # -----------------------
    def draw_center_line(self):
        for y in range(0, SCREEN_HEIGHT, 24):
            pygame.draw.rect(self.screen, GRAY, (SCREEN_WIDTH // 2 - 2, y, 4, 14))

    def draw_score(self):
        left_text = self.score_font.render(str(self.left_score), True, WHITE)
        right_text = self.score_font.render(str(self.right_score), True, WHITE)

        self.screen.blit(left_text, (SCREEN_WIDTH // 2 - 80, 40))
        self.screen.blit(right_text, (SCREEN_WIDTH // 2 + 60, 40))

    def draw_game_ui(self):
        title = self.info_font.render("PONG", True, BLUE)
        mode_text = "Double Ball: ON" if self.double_ball_enabled else "Double Ball: OFF"
        mode_surface = self.info_font.render(mode_text, True, YELLOW)

        self.screen.blit(title, (20, 15))
        self.screen.blit(mode_surface, (SCREEN_WIDTH - mode_surface.get_width() - 20, 15))

    def draw_start_screen(self):
        title = self.title_font.render("PONG", True, BLUE)
        subtitle = self.big_font.render("Press SPACE to Start", True, WHITE)
        mode = self.info_font.render("Press B to toggle Double Ball mode", True, YELLOW)

        current_mode = "Current Mode: Double Ball ON" if self.double_ball_enabled else "Current Mode: Double Ball OFF"
        current_mode_surface = self.info_font.render(current_mode, True, GREEN)

        controls = self.info_font.render("W / S = Move   ESC = Quit", True, WHITE)

        self.screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 110))
        self.screen.blit(subtitle, (SCREEN_WIDTH // 2 - subtitle.get_width() // 2, 200))
        self.screen.blit(mode, (SCREEN_WIDTH // 2 - mode.get_width() // 2, 250))
        self.screen.blit(current_mode_surface, (SCREEN_WIDTH // 2 - current_mode_surface.get_width() // 2, 285))
        self.screen.blit(controls, (SCREEN_WIDTH // 2 - controls.get_width() // 2, 340))

    def draw_game_over_screen(self):
        title = self.title_font.render("GAME OVER", True, RED)
        winner_text = self.big_font.render(f"{self.winner} Wins!", True, WHITE)
        score_text = self.info_font.render(
            f"Final Score: {self.left_score} - {self.right_score}",
            True,
            GREEN,
        )
        restart_text = self.info_font.render("Press SPACE to Play Again", True, WHITE)
        menu_text = self.info_font.render("Press R for Start Screen", True, WHITE)
        toggle_text = self.info_font.render("Press B to toggle Double Ball", True, YELLOW)

        self.screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 120))
        self.screen.blit(winner_text, (SCREEN_WIDTH // 2 - winner_text.get_width() // 2, 200))
        self.screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, 245))
        self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 300))
        self.screen.blit(menu_text, (SCREEN_WIDTH // 2 - menu_text.get_width() // 2, 335))
        self.screen.blit(toggle_text, (SCREEN_WIDTH // 2 - toggle_text.get_width() // 2, 370))

    def draw(self):
        self.screen.fill(BLACK)
        self.draw_center_line()

        if self.state == "start":
            self.draw_start_screen()

        elif self.state == "playing":
            self.draw_score()
            self.draw_game_ui()
            self.left_paddle.draw(self.screen)
            self.right_paddle.draw(self.screen)

            for ball in self.balls:
                ball.draw(self.screen)

        elif self.state == "game_over":
            self.draw_game_over_screen()

        pygame.display.flip()

    # -----------------------
    # Main loop
    # -----------------------
    def run(self):
        while True:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()


if __name__ == "__main__":
    game = PongGame()
    game.run()