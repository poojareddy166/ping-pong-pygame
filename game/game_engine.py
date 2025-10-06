import pygame
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)
        
        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)
        self.winning_score = 5

        # Load sound effects
        self.sound_paddle = pygame.mixer.Sound("sounds/paddle_hit.wav")
        self.sound_wall = pygame.mixer.Sound("sounds/wall_bounce.wav")
        self.sound_score = pygame.mixer.Sound("sounds/score.wav")

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        self.ball.move()
        self.ball.check_collision(self.player, self.ai)

        # Paddle collision sound
        if self.ball.rect().colliderect(self.player.rect()) or self.ball.rect().colliderect(self.ai.rect()):
            pygame.mixer.Sound.play(self.sound_paddle)

        # Wall collision sound
        if self.ball.y <= 0 or self.ball.y + self.ball.height >= self.height:
            pygame.mixer.Sound.play(self.sound_wall)

        # Score
        if self.ball.x <= 0:
            self.ai_score += 1
            pygame.mixer.Sound.play(self.sound_score)
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            pygame.mixer.Sound.play(self.sound_score)
            self.ball.reset()

        # AI tracking
        self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))

    def check_game_over(self, screen):
        winner_text = ""
        if self.player_score >= self.winning_score:
            winner_text = "Player Wins!"
        elif self.ai_score >= self.winning_score:
            winner_text = "AI Wins!"
        else:
            return False

        screen.fill((0, 0, 0))
        font = pygame.font.SysFont("Arial", 50)
        text_surface = font.render(winner_text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=(self.width//2, self.height//2))
        screen.blit(text_surface, text_rect)
        pygame.display.flip()
        pygame.time.delay(3000)
        return True

    def show_replay_options(self, screen):
        screen.fill((0, 0, 0))
        font = pygame.font.SysFont("Arial", 40)
        lines = [
            "Choose Game Mode:",
            "3 - Best of 3",
            "5 - Best of 5",
            "7 - Best of 7",
            "ESC - Exit"
        ]
        for i, line in enumerate(lines):
            text_surface = font.render(line, True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(self.width//2, self.height//2 - 100 + i*50))
            screen.blit(text_surface, text_rect)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        self.winning_score = 2
                        waiting = False
                    elif event.key == pygame.K_5:
                        self.winning_score = 3
                        waiting = False
                    elif event.key == pygame.K_7:
                        self.winning_score = 4
                        waiting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
