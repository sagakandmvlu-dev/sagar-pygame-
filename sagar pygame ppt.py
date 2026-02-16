import pygame
import sys

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 500, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ball Bounce")

# Colors
WHITE = (255, 255, 255)
BLUE  = (0, 0, 255)
BLACK = (0, 0, 0)

# Paddle setup
paddle = pygame.Rect(WIDTH//2 - 50, HEIGHT-20, 100, 10)

# Ball setup
ball = pygame.Rect(WIDTH//2, HEIGHT//2, 15, 15)
ball_speed = [4, -4]

# Game variables
clock = pygame.time.Clock()
score = 0
font = pygame.font.SysFont(None, 36)

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Paddle movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0:
        paddle.move_ip(-6, 0)
    if keys[pygame.K_RIGHT] and paddle.right < WIDTH:
        paddle.move_ip(6, 0)

    # Ball movement
    ball.move_ip(ball_speed[0], ball_speed[1])

    # Wall collision
    if ball.left <= 0 or ball.right >= WIDTH:
        ball_speed[0] = -ball_speed[0]
    if ball.top <= 0:
        ball_speed[1] = -ball_speed[1]
    if ball.bottom >= HEIGHT:
        pygame.quit()
        print("Game Over! Final Score:", score)
        sys.exit()

    # Paddle collision
    if ball.colliderect(paddle):
        ball_speed[1] = -ball_speed[1]
        score += 1

    # Drawing
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, paddle)
    pygame.draw.ellipse(screen, BLACK, ball)

    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)
